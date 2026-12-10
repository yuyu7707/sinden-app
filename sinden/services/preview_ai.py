"""見た目の確認用の仮の AI（開発サーバー専用）。

`SINDEN_FAKE_AI=1` でデバッグ起動したときだけ使う（`sinden/__init__.py`）。
本物の API を呼ばず、費用もかからない。文は決まったもので、鏡と灯の長さを確かめるためのもの。
"""

from sinden.services.ai import Reflection


def reflect(text: str) -> Reflection:
    head = text.strip().replace("\n", " ")[:30]
    return Reflection(
        mirror=(
            f"あなたは「{head}」と言いました。"
            "その言葉の奥に、わかってほしい気持ちと、不安があるように聞こえます。"
            "あなたはいま、大切にされていないと感じているのかもしれません。"
        ),
        danger=False,
        lamp=(
            "最近、帰りが遅い日が続いて、少し不安になっていました。"
            "責めたいのではなく、あなたと話す時間がほしいです。"
            "今夜、10分だけ、ふたりで話せますか。"
            "あなたの忙しさも、ちゃんと知りたいと思っています。"
        ),
    )
