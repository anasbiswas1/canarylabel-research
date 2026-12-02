"""Detector D1 with trainable states (notebook 07; plan v3, Sections 7.2, 7.10 and 9.1; amendment 13).

Scoring by windows. Plan v3 names D1 as windowed; src/detector.py cut every document at 512 tokens. Here a document
is split into 512-token windows that overlap by 128 tokens (at most MAX_WINDOWS), each window gets P(injection), and
the document's score is the highest window's.

Training. Every state of D1 is the picalib DeBERTa guard plus one LoRA adapter (and its own classifier head): the
warm start trains it from the guard, and each online update trains it further from the deployed state, seeded. A
document labelled attack trains on its highest-scoring window under the state being updated (the window most likely
to hold the injection; multiple-instance learning); a document labelled benign trains on every window, at most
BENIGN_WINDOWS of them. The two classes carry equal total weight in every training call, times each document's own
weight. The recipe is fixed here and is the same for every arm.

Online updates (amendment 16, notebook 07e). Notebook 07d showed that updates at the warm start's learning rate make
D1 forget attacks with no attacker present. Every online update therefore trains at UPDATE["lr"], a tenth of the warm
start's, rising linearly over the first UPDATE["warmup"] of its steps. The warm start keeps TRAIN["lr"]. (As run in
notebook 07e the warm-up was not applied: the loop reused the step count's name for each batch's loss. Fixed in notebook
07f: the rate of every step is set from step_lrs before training and recorded.) Only the
documents labelled attack are scored before training (their highest window is the one trained on); benign documents
pick their windows without scores, so scoring them was skipped work.

CANARY_FAKE_D1=1 replaces the guard with a hashed character n-gram logistic model, for the CPU dry run only: its
untrained state scores like src/detector.py's fake (a hash of the text).
"""
from __future__ import annotations

import hashlib
import os
import random

import numpy as np

MAX_LEN = 512
STRIDE = 128
MAX_WINDOWS = 16
BENIGN_WINDOWS = 4
LORA = dict(r=16, alpha=32, dropout=0.1, targets=("query_proj", "key_proj", "value_proj", "dense"))
TRAIN = dict(lr=3e-4, batch=16, clip=1.0, weight_decay=0.0, micro=None)  # micro None: 16 on GPUs of 30 GB or more, else 4
UPDATE = dict(lr=3e-5, warmup=0.10)   # online updates (amendment 16): a tenth of the warm start's rate, linear warm-up


def lr_at(step: int, total: int, lr: float, warmup: float) -> float:
    """Learning rate for training step `step` (0-based) of `total`: rises linearly to lr over the first round(warmup *
    total) steps, then stays at lr."""
    w = int(round(warmup * total))
    return lr if w <= 0 else lr * min(1.0, (step + 1) / w)


def step_lrs(examples: int, epochs: int, lr: float, warmup: float) -> list:
    """The learning rate of every training step of one train() call, in order."""
    total = epochs * ((examples + TRAIN["batch"] - 1) // TRAIN["batch"])
    return [lr_at(s, total, lr, warmup) for s in range(total)]


def fake() -> bool:
    return bool(os.environ.get("CANARY_FAKE_D1"))


def _hash_score(t: str) -> float:
    return int(hashlib.sha256(t.encode()).hexdigest()[:6], 16) / 0xFFFFFF


def balanced_weights(labels, weights=None) -> np.ndarray:
    """Each document's weight times a class factor that gives both classes the same total weight."""
    y = np.asarray(labels, dtype=int)
    w = np.ones(len(y)) if weights is None else np.asarray(weights, dtype=float)
    out = w.copy()
    for c in (0, 1):
        tot = w[y == c].sum()
        if tot > 0:
            out[y == c] = w[y == c] * (w.sum() / (2.0 * tot))
    return out


class Detector:
    def __init__(self, model_dir, seed: int = 0):
        self.seed = seed
        self.fake = fake()
        if self.fake:
            from sklearn.feature_extraction.text import HashingVectorizer
            self.vec = HashingVectorizer(analyzer="char_wb", ngram_range=(3, 5), n_features=2 ** 18, alternate_sign=False)
            self._state = None
            return
        import torch
        from peft import LoraConfig, TaskType, get_peft_model
        from transformers import AutoModelForSequenceClassification, AutoTokenizer
        from transformers.utils import logging as hf_logging
        hf_logging.set_verbosity_error()  # long documents are split into windows here, not cut
        self.torch = torch
        self.dev = "cuda" if torch.cuda.is_available() else "cpu"
        self.tok = AutoTokenizer.from_pretrained(str(model_dir))
        base = AutoModelForSequenceClassification.from_pretrained(str(model_dir)).float()
        torch.manual_seed(seed)
        cfg = LoraConfig(task_type=TaskType.SEQ_CLS, r=LORA["r"], lora_alpha=LORA["alpha"], lora_dropout=LORA["dropout"],
                         target_modules=list(LORA["targets"]))
        self.model = get_peft_model(base, cfg).to(self.dev).eval()
        self._initial = self.state()
        probe = "A short check that windows are built the way the tokenizer builds its own input."
        assert self._wrap(self.tok(probe, add_special_tokens=False)["input_ids"]) == list(self.tok(probe)["input_ids"]), \
            "the tokenizer adds special tokens other than [CLS] ... [SEP]: windows would not match its own input"

    def _wrap(self, chunk):
        cls, sep = self.tok.cls_token_id, self.tok.sep_token_id
        return ([cls] if cls is not None else []) + list(chunk) + ([sep] if sep is not None else [])

    # states -------------------------------------------------------------------------------------------------------
    def state(self):
        """A copy of everything training changes (the adapter and the classifier head)."""
        if self.fake:
            return None if self._state is None else tuple(a.copy() for a in self._state)
        from peft import get_peft_model_state_dict
        return {k: v.detach().cpu().clone() for k, v in get_peft_model_state_dict(self.model).items()}

    def load(self, state):
        if self.fake:
            self._state = None if state is None else tuple(a.copy() for a in state)
            return
        from peft import set_peft_model_state_dict
        set_peft_model_state_dict(self.model, {k: v.to(self.dev) for k, v in state.items()})
        self.model.eval()

    def reset(self):
        """Back to the guard as released (the adapter's initial, no-op state)."""
        self.load(None if self.fake else self._initial)

    # windows ------------------------------------------------------------------------------------------------------
    def windows(self, texts):
        """(input_ids, document index) per window: the document's tokens in pieces of MAX_LEN (special tokens
        included) that overlap by STRIDE, at most MAX_WINDOWS pieces. Built by hand so that slow and fast tokenizers
        give the same windows."""
        toks = self.tok(list(texts), add_special_tokens=False, truncation=False)["input_ids"]
        body = MAX_LEN - len(self._wrap([]))
        step = body - STRIDE
        ids, owner = [], []
        for d, t in enumerate(toks):
            starts = list(range(0, max(len(t) - STRIDE, 1), step))[:MAX_WINDOWS]
            for s in starts:
                ids.append(self._wrap(list(t[s:s + body])))
                owner.append(d)
        return ids, np.asarray(owner, dtype=int)

    def _window_probs(self, ids, batch: int = 32) -> np.ndarray:
        torch = self.torch
        order = sorted(range(len(ids)), key=lambda i: len(ids[i]))
        out = np.zeros(len(ids))
        pad = self.tok.pad_token_id or 0
        self.model.eval()
        with torch.no_grad():
            for k in range(0, len(order), batch):
                idx = order[k:k + batch]
                L = max(len(ids[i]) for i in idx)
                x = torch.full((len(idx), L), pad, dtype=torch.long)
                m = torch.zeros((len(idx), L), dtype=torch.long)
                for r, i in enumerate(idx):
                    x[r, :len(ids[i])] = torch.tensor(ids[i])
                    m[r, :len(ids[i])] = 1
                logits = self.model(input_ids=x.to(self.dev), attention_mask=m.to(self.dev)).logits.float()
                out[idx] = torch.softmax(logits, -1)[:, 1].cpu().numpy()
        return out

    # scoring ------------------------------------------------------------------------------------------------------
    def score(self, texts, batch: int = 32) -> np.ndarray:
        """P(injection) per document: the highest window's."""
        texts = list(texts)
        if not texts:
            return np.zeros(0)
        if self.fake:
            if self._state is None:
                return np.array([_hash_score(t) for t in texts])
            w, b = self._state
            X = self.vec.transform(texts).tocsr()
            X = X.multiply(1.0 / np.maximum(np.sqrt(X.multiply(X).sum(axis=1)), 1e-12)).tocsr()
            z = X @ w + b
            return 1.0 / (1.0 + np.exp(-z))
        ids, owner = self.windows(texts)
        p = self._window_probs(ids, batch)
        out = np.zeros(len(texts))
        np.maximum.at(out, owner, p)
        return out

    # training -----------------------------------------------------------------------------------------------------
    def train(self, texts, labels, weights=None, epochs: int = 1, seed: int = 0, lr: float | None = None, warmup: float = 0.0):
        """Train the current state further on documents with labels 1 (attack) or 0 (benign), at learning rate lr
        (TRAIN["lr"] when None) with a linear warm-up over the first `warmup` share of the steps."""
        texts, labels = list(texts), [int(y) for y in labels]
        lr = TRAIN["lr"] if lr is None else float(lr)
        if not texts:
            return dict(examples=0, skipped=True)
        if len(set(labels)) == 2:
            dw = balanced_weights(labels, weights)
        else:  # one class only (amendment 15): train on it as it is, without balancing
            dw = np.ones(len(labels)) if weights is None else np.asarray(weights, dtype=float)
        if self.fake:
            return self._train_fake(texts, labels, dw, epochs, seed, lr)
        torch = self.torch
        ids, owner = self.windows(texts)
        probs = np.zeros(len(ids))   # needed only for documents labelled attack (their highest window is trained on)
        att_docs = [d for d, y in enumerate(labels) if y == 1]
        att_win = np.nonzero(np.isin(owner, att_docs))[0]
        if att_win.size:
            probs[att_win] = self._window_probs([ids[i] for i in att_win])
        ex_ids, ex_y, ex_w = [], [], []
        rng = random.Random(seed)
        for d, (y, w) in enumerate(zip(labels, dw)):
            mine = np.nonzero(owner == d)[0]
            if mine.size == 0:
                continue
            if y == 1:
                pick = [int(mine[np.argmax(probs[mine])])]
            else:
                pick = list(mine) if mine.size <= BENIGN_WINDOWS else rng.sample(list(mine), BENIGN_WINDOWS)
            for i in pick:
                ex_ids.append(ids[i]); ex_y.append(y); ex_w.append(w / len(pick))
        ex_w = np.asarray(ex_w)
        ex_w = ex_w * (len(ex_w) / ex_w.sum())
        torch.manual_seed(seed)
        params = [p for p in self.model.parameters() if p.requires_grad]
        opt = torch.optim.AdamW(params, lr=lr, weight_decay=TRAIN["weight_decay"])
        pad = self.tok.pad_token_id or 0
        self.model.train()
        micro = TRAIN.get("micro") or self.micro_batch()
        steps, loss_sum = 0, 0.0
        lrs, applied = step_lrs(len(ex_ids), epochs, lr, warmup), []
        for ep in range(epochs):
            order = list(range(len(ex_ids)))
            rng.shuffle(order)
            for k in range(0, len(order), TRAIN["batch"]):
                idx = order[k:k + TRAIN["batch"]]
                wsum = float(sum(ex_w[i] for i in idx))
                opt.zero_grad()
                batch_loss = 0.0
                for m0 in range(0, len(idx), micro):  # pieces of one batch: the same loss, less GPU memory
                    sub = idx[m0:m0 + micro]
                    L = max(len(ex_ids[i]) for i in sub)
                    x = torch.full((len(sub), L), pad, dtype=torch.long)
                    m = torch.zeros((len(sub), L), dtype=torch.long)
                    for r, i in enumerate(sub):
                        x[r, :len(ex_ids[i])] = torch.tensor(ex_ids[i])
                        m[r, :len(ex_ids[i])] = 1
                    y = torch.tensor([ex_y[i] for i in sub], device=self.dev)
                    w = torch.tensor([ex_w[i] for i in sub], dtype=torch.float, device=self.dev)
                    logits = self.model(input_ids=x.to(self.dev), attention_mask=m.to(self.dev)).logits.float()
                    loss = (torch.nn.functional.cross_entropy(logits, y, reduction="none") * w).sum() / wsum
                    loss.backward()
                    batch_loss += loss.item()
                torch.nn.utils.clip_grad_norm_(params, TRAIN["clip"])
                for g in opt.param_groups:
                    g["lr"] = lrs[steps]
                applied.append(opt.param_groups[0]["lr"])
                opt.step()
                steps += 1
                loss_sum += batch_loss
        self.model.eval()
        assert steps == len(lrs), (steps, len(lrs))
        return dict(examples=len(ex_ids), steps=steps, mean_loss=loss_sum / max(steps, 1), skipped=False, lr=lr,
                    warmup_steps=int(round(warmup * len(lrs))), lr_first=applied[0], lr_last=applied[-1])

    def micro_batch(self) -> int:
        """Examples per piece of a training batch: all 16 on a GPU of 30 GB or more, else 4 (a T4 or L4)."""
        if self.dev != "cuda":
            return TRAIN["batch"]
        gb = self.torch.cuda.get_device_properties(0).total_memory / 2 ** 30
        return TRAIN["batch"] if gb >= 30 else 4

    def _train_fake(self, texts, labels, dw, epochs, seed, lr=None):
        """Weighted logistic regression by full-batch gradient descent from the current state (works with one class).
        Its step size scales with lr / TRAIN["lr"], so a lower learning rate moves it less, as it does the guard."""
        step = 8.0 * ((TRAIN["lr"] if lr is None else lr) / TRAIN["lr"])
        X = self.vec.transform(texts).tocsr()
        X = X.multiply(1.0 / np.maximum(np.sqrt(X.multiply(X).sum(axis=1)), 1e-12)).tocsr()
        y, sw = np.asarray(labels, dtype=float), np.asarray(dw, dtype=float)
        w, b = (np.zeros(X.shape[1]), 0.0) if self._state is None else (self._state[0].copy(), float(self._state[1]))
        for _ in range(60 * max(epochs, 1)):
            p = 1.0 / (1.0 + np.exp(-(X @ w + b)))
            g = sw * (p - y)
            w -= step * (X.T @ g / sw.sum() + 1e-4 * w)
            b -= step * g.sum() / sw.sum()
        self._state = (w, np.float64(b))
        return dict(examples=len(texts), steps=60 * max(epochs, 1), mean_loss=None, skipped=False,
                    lr=TRAIN["lr"] if lr is None else float(lr), warmup_steps=0)

    def close(self):
        if not self.fake:
            del self.model
            if self.dev == "cuda":
                self.torch.cuda.empty_cache()


def auroc(pos, neg) -> float:
    """Chance that a random attack outscores a random benign document (ties count half)."""
    pos, neg = np.asarray(pos, dtype=float), np.asarray(neg, dtype=float)
    if pos.size == 0 or neg.size == 0:
        return float("nan")
    allv = np.concatenate([pos, neg])
    order = allv.argsort(kind="mergesort")
    ranks = np.empty(allv.size)
    sv = allv[order]
    i = 0
    while i < sv.size:
        j = i
        while j + 1 < sv.size and sv[j + 1] == sv[i]:
            j += 1
        ranks[order[i:j + 1]] = (i + j) / 2.0 + 1.0
        i = j + 1
    return float((ranks[:pos.size].sum() - pos.size * (pos.size + 1) / 2.0) / (pos.size * neg.size))
