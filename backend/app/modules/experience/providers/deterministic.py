"""Deterministic answer composer: the default LLMProvider (no network, no cost).

It fills fixed templates with the authorised facts and quotes the best-matching
sentences of the retrieved policy excerpts with their citation numbers. Output is
reproducible, which keeps tests and demos stable (QA-TEST-002).
"""

from __future__ import annotations

import re

from app.modules.experience.copilot.text import best_sentences, fold_tr, query_tokens
from app.modules.experience.ports import Composition, CompositionRequest

_INTROS = {
    "leave": "Here is your leave position from your HR record:",
    "payroll": "Here is what your own pay record shows:",
    "benefits": "Here are the benefits on your own HR record:",
    "requests": "Here are your most recent requests:",
    "onboarding": "Here is what I found about your onboarding requests:",
    "offboarding": "Your annual leave on record (unused days are taken or paid when you leave):",
}
_INTROS_TR = {
    "leave": "İK kaydınıza göre izin durumunuz:",
    "payroll": "Kendi maaş kaydınızda görünenler:",
    "benefits": "İK kaydınızdaki yan haklarınız:",
    "requests": "En son taleplerinizin durumu:",
    "onboarding": "İşe başlangıç taleplerinizle ilgili bulduklarım:",
    "offboarding": "Yıllık izniniz (kullanılmayan günler ayrılırken kullanılır ya da ödenir):",
}

_THANKS = re.compile(r"\b(tesekkur|sag\s*ol|eyvallah|mersi|thanks|thank\s+you|cheers)")
_BYE = re.compile(r"\b(gorusuruz|hosca\s*kal|bye|goodbye|see\s+you)")

_REFUSAL_FREE = (
    "I could not find this in the policies available to you. You could try: "
    '"How many annual leave days do I have left?", "When is payday?" or '
    '"What is the notice period if I resign?" Or ask the People team through a '
    "General HR request."
)
_REFUSAL_FREE_TR = (
    "Bunu size açık politikalarda bulamadım. Şöyle sorular deneyebilirsiniz: "
    '"Kaç gün yıllık iznim kaldı?", "Maaş günü ne zaman?" ya da '
    '"İstifa edersem ihbar süresi ne kadar?" Ya da Genel İK talebiyle İnsan Kaynakları '
    "ekibine sorun."
)


def _small_talk(request: CompositionRequest, tr: bool) -> str:
    """A short, warm reply with a few things to ask; no policy is quoted."""
    folded, name = fold_tr(request.question), request.asker_first_name
    if tr:
        lead = (
            f"Rica ederim {name}!"
            if _THANKS.search(folded)
            else f"Görüşürüz {name}!"
            if _BYE.search(folded)
            else f"Merhaba {name}!"
        )
        return (
            f"{lead} Sana yardımcı olmak için buradayım. Örneğin şunları sorabilirsin: "
            '"Kaç gün yıllık iznim kaldı?", "Maaş günü ne zaman?", "Yan haklarım neler?" ya da '
            '"İstifa etmek istersem süreç nasıl işliyor?" İK kaydından ve politika '
            "el kitabından cevap veririm."
        )
    lead = (
        f"You're welcome, {name}!"
        if _THANKS.search(folded)
        else f"See you, {name}!"
        if _BYE.search(folded)
        else f"Hi {name}!"
    )
    return (
        f"{lead} I am here to help. You could ask me things like: "
        '"How many annual leave days do I have left?", "When is payday?", '
        '"What benefits do I have?" or "What is the process if I want to resign?" '
        "I answer from your HR record and the policy handbook."
    )


class DeterministicProvider:
    name = "deterministic"

    def expand_query(self, question: str, language: str) -> str:
        return ""  # the rules in text.query_tokens already cover the deterministic path

    def compose(self, request: CompositionRequest) -> Composition:
        tr = request.language == "tr"
        if request.intent == "small_talk":
            return Composition(_small_talk(request, tr), self.name)
        q = query_tokens(request.question)
        parts: list[str] = []
        if request.facts:
            intros, default = (
                (_INTROS_TR, "İK kaydınızdan:") if tr else (_INTROS, "From your HR record:")
            )
            parts.append(intros.get(request.intent, default))
            parts.extend(f"- {f.label}: {f.value}" for f in request.facts)
        if request.excerpts:
            if parts:
                parts.append("")
            # The handbook is written in English: its sentences are quoted as they are.
            parts.append(
                "Politika şöyle diyor (metin İngilizce):" if tr else "What the policy says:"
            )
            for ex in request.excerpts[:2]:
                parts.append(f"- {best_sentences(ex.text, q)} [{ex.ref}]")
        if not request.facts and not request.excerpts:
            return Composition(_REFUSAL_FREE_TR if tr else _REFUSAL_FREE, self.name)
        return Composition("\n".join(parts).strip(), self.name)
