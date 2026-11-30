"""Build the Lecture 15 study note from the shared Lecture 1 template."""
from html import escape
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / 'site'
VIDEOS = [
    ('Overview', 'zhdwGg00YZk'), ('Contents 1', 'LRRhEGu98ss'),
    ('Contents 2', 'yD_gLxMUSeM'), ('Problem Solving', 'DiznsXnjwpg'),
    ('Summary', 'U7s0-6vpdb0'),
]
slides = []


def card(title, *paragraphs, kind='card'):
    return f'<div class="{kind}"><h3>{title}</h3>' + ''.join(f'<p>{s}</p>' for s in paragraphs) + '</div>'


def formula(text):
    return f'<span class="formula">{text}</span>'


def table(headers, rows):
    head = ''.join(f'<th scope="col">{s}</th>' for s in headers)
    body = ''.join('<tr>' + ''.join(f'<td>{s}</td>' for s in row) + '</tr>' for row in rows)
    return f'<table class="term-table"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'


def add(n, title, evidence, *prose, eq='', correction='', role='Concept'):
    assert n == len(slides) + 1
    blocks = card('원본 교정 · 적용 조건', correction, kind='callout') if correction else ''
    if role == 'Concept':
        blocks += card('핵심 해설', *prose)
    else:
        blocks += card('슬라이드 안내', *prose, kind='quiet-card')
    if eq:
        blocks += card('식과 기호', *(formula(line) for line in eq.split(' | ')))
    slides.append((title, evidence, blocks, role))


add(1, "평면 강체의 충격량과 운동량", "원본 표지",
    "힘이 작용한 시간이 알려졌거나 두 물체가 짧게 충돌할 때, 충돌 전후의 선속도와 각속도를 연결하는 방법을 다룹니다.",
    role="Title")

add(2, "당구공에 속도와 회전을 함께 주려면", "Overview 00:17–00:43",
    "Overview(개요)는 당구 큐로 공에 원하는 속도와 회전을 주는 상황에서 출발합니다. 공이 받은 impulse(충격량)가 같아도 힘의 작용선이 중심에서 얼마나 떨어져 있는지에 따라 회전 변화가 달라집니다.",
    role="Divider")

add(3, "도입 보조 영상", "원본 영상 링크",
    "<a href=\"https://youtu.be/VO38xJmzxkg\" target=\"_blank\" rel=\"noreferrer\">원본 슬라이드에 수록된 보조 영상 열기</a>",
    role="Video link")

add(4, "Contents 1 · 한 강체의 운동량", "Contents 1 · 구분",
    "한 물체의 병진과 회전을 각각 어떻게 기록하는지 살펴봅니다.",
    role="Divider")

add(5, "공의 속도가 변하고 회전도 생기는 이유", "Contents 1 00:17–00:56",
    "야구공이나 당구공이 맞으면 contact force(접촉력)가 작용한 짧은 동안 선속도가 변합니다. 힘의 작용선이 질량중심 G를 비껴가면 G 주위로도 돌림 효과가 생깁니다. 전자는 linear impulse(선충격량), 후자는 angular impulse(각충격량)로 계산합니다.")

add(6, "구하려는 물리량으로 풀이 방법을 고릅니다", "Contents 1 00:56–01:29",
    "특정 순간의 힘과 가속도에는 Newton’s second law(뉴턴의 제2법칙)를 씁니다. 두 위치 사이의 속력에는 work and energy(일과 에너지), 정해진 시간 동안 속도가 얼마나 변하는지에는 impulse and momentum(충격량과 운동량)이 맞습니다. 같은 힘도 이동 거리에 대해 적분하면 일, 시간에 대해 적분하면 충격량이 됩니다.",
    eq="∫ F · dr = U　　∫ F dt = J")

add(7, "충격량은 힘–시간 그래프 아래의 면적입니다", "Contents 1 01:10–02:04",
    "시각 1의 momentum(운동량)에 그 사이의 external impulse(외부 충격량)를 더하면 시각 2의 운동량이 됩니다. 힘이 계속 변하면 곡선 아래의 부호 있는 면적을 구합니다. FΔt를 쓸 때 F는 일정한 힘 또는 그 구간의 평균 힘입니다.",
    eq="L₂ − L₁ = ∫₁² ΣF외 dt　　[J] = N·s = kg·m/s")

add(8, "입자들의 운동량을 질량중심에 모읍니다", "Contents 1 02:04–03:00",
    "각 입자의 질량과 속도를 곱해 모두 더하면 강체의 linear momentum(선운동량) L이 됩니다. 입자가 G의 어느 쪽에서 움직였는지까지 보존하려면 G에서 각 입자까지의 위치벡터와 입자 운동량의 외적도 합해야 합니다. 이 두 번째 양이 angular momentum(각운동량) H_G입니다.",
    eq="L = Σmᵢvᵢ = m v_G　　H_G = Σ r<sub>i/G</sub> × (mᵢvᵢ)")

add(9, "평면 강체의 각운동량은 어떻게 단순해지는가", "Contents 1 03:00–03:50",
    "그림처럼 얇은 판이 평면에서 돌거나 운동 평면에 대해 질량 분포가 대칭이면, 수직축의 angular momentum(각운동량)은 그 축에 대한 mass moment of inertia(질량관성모멘트)와 각속도의 곱입니다. 같은 ω라도 질량이 축에서 멀리 분포할수록 H_G가 큽니다.",
    eq="H_G,z = I_G ω　　[H] = kg·m²/s")

add(10, "세 칸의 충격량–운동량도", "Contents 1 03:50–04:17",
    "왼쪽에는 initial momentum(초기 운동량), 가운데에는 구간 전체의 external impulse(외부 충격량), 오른쪽에는 final momentum(최종 운동량)을 그립니다. 양 끝에는 병진 m v_G와 회전 I_Gω를 함께 적습니다. 가운데 화살표는 순간 힘을 보여 주는 자유물체도와 단위가 다릅니다.")

add(11, "평면 문제에서 얻는 독립 방정식 세 개", "Contents 1 04:13–04:41",
    "좌우를 x, 위아래를 y로 두면 두 linear impulse equations(선충격량 방정식)를 얻습니다. 여기에 한 기준점에 대한 angular impulse equation(각충격량 방정식)을 더합니다. 반시계 방향을 양으로 택했다면 초기·최종 각운동량과 외력 모멘트에 같은 규칙을 씁니다.",
    eq="ΔLₓ = ∫ΣFₓ dt　　ΔLᵧ = ∫ΣFᵧ dt　　ΔH_O = ∫ΣM_O dt (고정점 O)")

add(12, "붙는 구와 막대에서 ‘직전’과 ‘직후’", "Contents 1 04:41–05:30",
    "구 S가 initially at rest(처음에 정지한) 막대 AB의 끝에 부딪혀 sticks to it(달라붙습니다). Immediately before impact(충돌 직전)와 immediately after impact(충돌 직후) 사이에 자세는 거의 그대로지만 속도는 달라집니다. 막대 끝 B와 구는 이후 같은 속도로 움직입니다.")

add(13, "구만 그리면 접촉 충격량이 보입니다", "Contents 1 05:30–05:59",
    "오른쪽으로 움직이는 구에 막대가 왼쪽 contact impulse(접촉 충격량)를 줍니다. 구의 초기 운동량에서 그 크기를 빼면 구의 최종 운동량입니다. 그림의 화살표는 구 하나를 고립시킨 것이므로 막대가 받는 반대쪽 충격량까지 더하지 않습니다.",
    eq="mₛ vₛ − J = mₛ v′ₛ　　(오른쪽 +)")

add(14, "막대에는 접촉 충격량과 핀 충격량이 작용합니다", "Contents 1 05:59–07:08",
    "막대는 처음에 정지해 있으므로 두 초기 운동량이 모두 0입니다. B에서 구가 오른쪽으로 밀고, 고정 핀 A에서는 두 방향의 reaction impulse(반력 충격량)가 생길 수 있습니다. 직후의 병진 운동량은 G에, 회전 운동량은 G 주위에 그립니다.",
    correction="왼쪽 그림의 구 운동량 화살표는 접근 상황을 보이기 위한 것입니다. 막대만의 초기 운동량 식에서는 구의 항을 빼고 계산합니다.")

add(15, "고정축 O와 질량중심 G에서 본 각운동량", "Contents 1 07:08–07:55",
    "O에서 보면 G도 반지름 d인 원을 움직입니다. 따라서 angular momentum(각운동량)은 G 주위 회전 I_Gω에, G가 옮겨 가면서 만드는 m v_G d를 합한 값입니다. v_G=dω를 대입하면 parallel-axis theorem(평행축 정리)의 I_O가 자연스럽게 나옵니다.",
    eq="H_O = I_Gω + md v_G = (I_G + md²)ω = I_Oω")

add(16, "고정 핀을 지나가는 힘은 그 핀에 대한 모멘트가 0입니다", "Contents 1 07:55–08:30",
    "고정 핀의 reaction force(반력)는 크더라도 O까지의 수직거리가 0입니다. 그래서 O 기준 식으로 먼저 각속도를 구하고, 필요할 때 x·y 선충격량 식으로 핀의 충격량을 구할 수 있습니다. 다른 외부 토크가 O 주위로 작용하면 적분에 포함합니다.",
    eq="I_Oω₁ + ∫₁² ΣM_O dt = I_Oω₂")

add(17, "Contents 2 · 여러 강체와 충돌", "Contents 2 · 구분",
    "두 물체를 하나의 계로 묶었을 때 상쇄되는 충격량과 외부에서 들어오는 충격량을 구별합니다.",
    role="Divider")

add(18, "구할 힘에 맞춰 계의 경계를 정합니다", "Contents 2 00:17–01:09",
    "여러 강체를 한 system(계)으로 묶으면 물체 사이의 힘을 지울 수 있습니다. 전체 속도나 각속도를 구할 때 편리합니다. 반면 두 기어 사이의 접선력처럼 내부에서 주고받는 힘 자체가 미지수라면 각 기어를 따로 떼어 식을 세워야 합니다.")

add(19, "내부 충격량은 상쇄되어도 각 물체의 운동량은 남습니다", "Contents 2 01:09–01:44",
    "같은 접점에서 같은 시간 동안 주고받은 internal impulses(내부 충격량)는 크기가 같고 방향이 반대입니다. 계 전체의 식에서 이 쌍과 그 모멘트는 상쇄됩니다. 두 물체가 따로 움직이면 각 질량중심의 운동량과 각 물체의 회전 운동량은 모두 합해야 합니다.")

add(20, "구와 막대의 두 접촉 화살표를 지우는 이유", "Contents 2 01:44–02:28",
    "위 그림의 구에는 왼쪽 충격량이, 아래 그림의 막대에는 그와 같은 크기의 오른쪽 충격량이 그려집니다. 작용·반작용 쌍이기 때문에 두 식을 더하는 순간 상쇄됩니다. 바깥 지지대가 주는 pin impulse(핀 충격량)는 이 쌍에 속하지 않습니다.")

add(21, "개별 물체의 도식을 나란히 읽기", "Contents 2 02:27–03:15",
    "첫째 줄을 읽으면 구의 선속도 변화, 둘째 줄을 읽으면 막대의 병진과 회전 변화를 알 수 있습니다. 구가 잃은 운동량 전부를 막대의 최종 선운동량으로 놓으면 핀의 외부 충격량을 놓칩니다. 먼저 두 줄에서 같은 B의 접촉항만 짝지어 보십시오.")

add(22, "결합 계에서 빠뜨리기 쉬운 구의 최종 운동량", "Contents 2 03:06–03:52",
    "결합 계의 가운데에는 A의 pin impulse(핀 충격량)만 남습니다. 직후에 붙은 구의 속력은 v′ₛ=AB·ω′, 막대 중심 속력은 v′_G=AG·ω′입니다. 같은 각속도로 돌아도 두 점의 선속력은 다릅니다.",
    eq="H_A,₂ = I_A,막대 ω′ + mₛ(AB)²ω′",
    correction="오른쪽 그림은 막대의 운동량을 표시하고 구의 최종 항은 생략합니다. 구와 막대를 합친 계의 식에는 구의 운동량도 포함합니다.")

add(23, "스케이터가 팔을 모으면 왜 빨라지는가", "Contents 2 03:52–05:14",
    "스케이터의 수직축에 대한 external angular impulse(외부 각충격량)가 무시될 때 H가 일정합니다. 팔을 몸 가까이 가져오면 질량 분포가 축에 가까워져 I가 작아지고 ω가 커집니다. 운동에너지 T=H²/(2I)는 이때 증가할 수 있고 그 에너지는 몸이 한 일에서 옵니다.",
    eq="I₁ω₁ = I₂ω₂",
    correction="영상에서 에너지도 유지된다는 표현이 섞입니다. 이 자세 변화의 보존량은 수직축 각운동량입니다.")

add(24, "선운동량 보존과 각운동량 보존의 조건", "Contents 2 05:14–05:48",
    "Net external impulse(알짜 외부 충격량)가 0이면 계의 선운동량이 보존됩니다. 고정점 O에 대한 net external angular impulse(알짜 외부 각충격량)도 0이면 그 점에 대한 각운동량이 보존됩니다. 외력이 전혀 없는 고립계는 두 조건을 만족합니다. 합력만 0인 우력은 각운동량을 바꿀 수 있습니다.",
    eq="ΣJ외 = 0 ⇒ L₂ = L₁　　∫ΣM_O dt = 0 ⇒ H_O,₂ = H_O,₁")

add(25, "핀 반력이 있어도 특정 점의 각운동량은 보존될 수 있습니다", "Contents 2 05:48–06:23",
    "알짜 외부 충격량이 0이 아니어도, 그 작용선이 모두 고정점 O를 지나고 외부 우력 충격량이 없으면 O에 대한 모멘트 적분은 0입니다. 따라서 H_O를 먼저 보존시키고 선운동량 변화로 미지의 reaction impulse(반력 충격량)를 계산할 수 있습니다.")

add(26, "기준점을 G에서 A로 옮기면 무엇이 달라지는가", "Contents 2 08:39–09:30",
    "구와 막대를 한 계로 잡습니다. A를 지나는 수평 반력 충격량의 작용선은 막대 중심 G를 지나지 않습니다. 그림 위에 A와 G에서 이 작용선까지 내린 수직거리를 각각 그려 보면 두 점에서 답이 달라지는 이유가 드러납니다.")

add(27, "고정점 A만 보존식을 쓸 수 있는 이유", "Contents 2 09:30–10:12",
    "원본의 세 답은 순서대로 No, Yes, No입니다. G에 대해서는 핀 반력의 각충격량이 남고, A에 대해서는 모멘트팔이 0입니다. 계 전체의 linear momentum(선운동량)에는 외부 핀 충격량이 남습니다. 충돌이 짧아서 중력 충격량을 무시한다는 조건에서의 판정입니다.")

add(28, "Problem Solving · 기어, 구름, 충돌", "Problem Solving · 구분",
    "영상은 PDF 예제 1·2·3·5 순서입니다. PDF에는 예제 4·6과 그룹 문제 두 개가 더 수록되어 있습니다.",
    role="Divider")

add(29, "예제 1 · 맞물린 두 기어가 600 rpm에 이르는 시간", "Problem Solving 00:17–01:34",
    "기어 B에 일정한 couple moment(우력 모멘트) 6 N·m를 가합니다. 두 기어는 initially at rest(처음에 정지한 상태)이고 맞물림에서 미끄러지지 않습니다. 구할 것은 B가 600 rpm에 도달하는 시간과 B가 A에 가하는 tangential force(접선력)입니다. 그림의 r은 접선력의 팔이고 k는 I=mk²에 쓰는 회전반경입니다.",
    eq="I_A = 10(0.200)² = 0.400 kg·m²　　I_B = 3(0.080)² = 0.0192 kg·m²")

add(30, "두 기어의 각속도는 반대 방향입니다", "Problem Solving 01:34–02:16",
    "맞물린 점의 접선속력은 같으므로 r_A|ω_A|=r_B|ω_B|입니다. 작은 B가 빠르고 큰 A가 느립니다. B의 목표 속력을 먼저 rad/s로 바꾼 다음 각각의 고정축에 대한 angular impulse(각충격량)를 씁니다.",
    eq="|ω_B| = 600(2π/60) = 62.83 rad/s　　|ω_A| = (0.100/0.250)|ω_B| = 25.13 rad/s")

add(31, "공통 미지수 Ft를 먼저 구합니다", "Problem Solving 02:16–04:48",
    "각 기어가 실제로 도는 방향으로 크기 식을 씁니다. A에서는 접선력만 모멘트를 만들고 B에서는 모터가 구동하며 접선력은 회전을 방해합니다. 핀 반력은 각각 자기 축에 대한 모멘트가 0입니다.",
    eq="(Ft)r_A = I_A|ω_A| ⇒ Ft ≈ 40.21 N·s | Mt − (Ft)r_B = I_B|ω_B|")

add(32, "접선 충격량을 작용시간으로 나누면 접선력입니다", "Problem Solving 04:29–05:06",
    "A에서 얻은 Ft를 B 식에 넣으면 t≈(1.206+4.021)/6=0.871 s입니다. 따라 도는 A의 관성 때문에 모터가 B만 돌릴 때보다 오래 걸립니다. 기어의 관성과 모터 토크가 일정하므로 일정한 접선력의 크기는 Ft를 t로 나눠 구합니다.",
    eq="t ≈ 0.871 s　　F ≈ 40.21/0.8713 = 46.2 N")

add(33, "같은 기어에서 회전수와 시간은 다른 질문입니다", "Problem Solving 04:54–05:35",
    "<a href=\"lecture14.html#slide-44\">렉쳐 14의 기어 예제</a>에서는 정해진 속력까지 몇 바퀴 돌았는지를 일과 에너지로 구했습니다. 여기서는 같은 접선력을 얻되, moment × time(모멘트 × 시간)으로 시간을 바로 구합니다. 문제의 determine the time required(필요한 시간을 구하라)가 방법을 고르는 단서입니다.")

add(34, "예제 2 · 회전 없이 미끄러지던 구가 구르기까지", "Problem Solving 05:35–07:15",
    "균질한 실구를 오른쪽 속력 v₁로 보냈는데 처음 ω₁=0입니다. Rough horizontal surface(거친 수평면)이므로 바닥에 대해 오른쪽으로 미끄러지는 접점에 왼쪽 운동마찰력이 작용합니다. 이 한 힘이 중심을 감속시키는 동시에 구를 시계 방향으로 돌립니다.")

add(35, "구름 조건을 적용하는 시점을 먼저 구분합니다", "Problem Solving 07:15–07:59",
    "Sliding(미끄러짐) 동안은 접점이 바닥에 대해 움직이므로 v_G=rω를 미리 쓸 수 없습니다. 먼저 v_G(t)와 ω(t)를 따로 구합니다. 두 변화가 진행되어 바닥 접점의 속도가 처음 0이 되는 순간에만 rolling without slipping(미끄럼 없는 구름) 조건을 사용합니다.")

add(36, "운동마찰력이 중심 속력을 줄입니다", "Problem Solving 07:59–09:34",
    "수평면에서 연직 방향의 운동량은 변하지 않아 N=mg입니다. 일정한 kinetic friction(운동마찰력)의 크기는 F=μₖmg이고 방향은 왼쪽입니다. 오른쪽을 양으로 잡아 x방향 운동량 식을 세우면 시간이 지날수록 중심 속력이 줄어듭니다.",
    eq="m v₁ − μₖmg t = m v_G(t)　⇒　v_G(t) = v₁ − μₖg t")

add(37, "같은 마찰력이 중심 주위 회전을 키웁니다", "Problem Solving 09:34–10:25",
    "구의 중심 G에 대해 무게와 수직항력의 모멘트는 0입니다. 왼쪽 마찰력만 반지름 r의 팔을 가지며 시계 방향으로 돌립니다. 이 예제에서는 시계 방향의 각속력 크기를 ω로 씁니다.",
    eq="I_G = (2/5)mr²　　(μₖmg)r t = I_Gω　⇒　ω(t) = 5μₖg t/(2r)")

add(38, "접점 속도는 병진과 회전의 합입니다", "Problem Solving 10:25–11:04",
    "바닥과 닿는 점 C에서 중심 병진은 오른쪽, 회전이 만드는 접선속도는 왼쪽입니다. 처음에는 병진만 존재합니다. 운동마찰력 덕분에 병진은 작아지고 회전은 커져 두 성분이 상쇄되는 순간이 옵니다.",
    eq="v_C,x = v_G − rω　　미끄럼이 끝날 때 v_C,x = 0")

add(39, "미끄럼이 끝나는 시간을 풉니다", "Problem Solving 10:46–11:31",
    "v_G=rω에 앞의 두 식을 넣으면 v₁−μₖgt=(5/2)μₖgt입니다. 오른쪽과 왼쪽에서 같은 시간 t를 쓰는 것이 중요합니다. v₁=(7/2)μₖgt로 모으면 결과가 나옵니다.",
    eq="t₂ = 2v₁/(7μₖg)　　(v₁ > 0, μₖ > 0)")

add(40, "질량이 식에서 사라지는 이유", "Problem Solving 08:19–09:34 · 병진식 재정리",
    "그림의 x식은 F에 의한 momentum change(운동량 변화), y식은 수직항력과 무게의 상쇄입니다. 수평 운동량 변화량도 마찰력도 질량에 비례하므로 질량을 약분할 수 있습니다. 같은 재질·초기 속도의 균질 실구라면 질량이 달라도 중심 속력의 감소율은 같습니다.")

add(41, "마찰계수는 구름에 도달하는 시간에 영향을 줍니다", "Problem Solving 10:46–11:43 · 회전식 재정리",
    "y축 수직반력 자체는 토크를 주지 않습니다. μₖ가 크면 더 큰 마찰력이 병진을 더 빨리 줄이고 회전을 더 빨리 만듭니다. 따라서 t₂는 μₖ에 반비례합니다. μₖ=0이고 처음에 회전하지 않는다면 이 과정으로 순수 구름에 도달하지 않습니다.")

add(42, "구름이 시작되는 순간의 선속력과 각속력", "Problem Solving 11:24–12:06",
    "t₂에서 v_G=v₁−(2/7)v₁이므로 오른쪽으로 5v₁/7입니다. 그 순간의 ω₂는 v_G/r이므로 시계 방향으로 5v₁/(7r)입니다. μₖ가 결과에서 사라지는 이유는 큰 마찰력이 짧게 작용해 같은 전환 조건에 도달하기 때문입니다.",
    eq="v_G,₂ = (5/7)v₁ →　　|ω₂| = 5v₁/(7r) (시계 방향)")

add(43, "힘–가속도 풀이와 맞춰 보기", "Problem Solving 11:49–12:06",
    "<a href=\"lecture13.html#slide-94\">렉쳐 13의 예제 5</a>에서는 a_G와 α를 먼저 구했습니다. 여기서는 그 운동방정식을 시간에 대해 적분한 impulse–momentum principle(충격량–운동량 원리)로 같은 결과를 얻었습니다. 어느 쪽에서도 미끄럼이 멎기 전에는 구름 조건을 쓰지 않습니다.")

add(44, "예제 3 · 회전축에서 바깥으로 움직이는 두 구", "Problem Solving 12:06–13:54",
    "수평 막대와 질량 1 kg, 반지름 0.100 m인 두 실구가 함께 6 rad/s로 회전합니다. 줄을 끊으면 두 구는 축에서 0.150 m인 위치에서 0.600 m인 스토퍼까지 이동합니다. 구가 스토퍼에 닿아 상대적인 반지름 방향 운동을 멈춘 뒤의 각속력과 손실 에너지를 구합니다.")

add(45, "회전축에 대한 외부 각충격량을 조사합니다", "Problem Solving 13:54–14:28",
    "막대·두 구·스토퍼를 한 계로 잡습니다. 축 반력과 무게는 수직 회전축 y에 대한 모멘트를 만들지 않습니다. 그러므로 두 상태의 Hᵧ가 같습니다. 스토퍼와의 plastic impact(소성 충돌)로 운동에너지는 줄 수 있어 별도로 비교해야 합니다.")

add(46, "세 칸의 그림에서 y축 성분만 꺼냅니다", "Problem Solving 14:28–15:57",
    "반력이 그림에 있는 사실과 y축에 대한 angular impulse(각충격량)가 0인 사실은 양립합니다. 구의 반지름 방향 속도는 중간 과정에 존재할 수 있지만 축으로부터 바깥을 향하는 운동량은 y축 주위 각운동량에 기여하지 않습니다. 처음과 마지막에는 각 구가 막대와 함께 돕니다.")

add(47, "두 구와 막대 하나를 빠짐없이 셉니다", "Problem Solving 15:57–16:46",
    "각 구는 자체 중심을 도는 Iₛ와 축에서 떨어진 mr²을 모두 가집니다. 두 구에서 나온 항은 2배, 막대의 I_R은 한 번 더합니다. 이 합을 각 상태에서 구한 뒤에 I₁ω₁=I₂ω₂를 씁니다.",
    eq="I계(r) = I_R + 2(Iₛ + mr²)　　ω₂ = ω₁ I계(r₁)/I계(r₂)",
    correction="아래쪽 비율식은 두 구의 계수 2가 빠졌습니다. 바로 위의 두 구를 모두 센 각운동량 식을 기준으로 계산합니다.")

add(48, "구 자체의 관성모멘트와 축까지의 거리를 구분합니다", "Problem Solving 16:32–17:02",
    "구 반지름 a=0.100 m로 Iₛ를 구하고, 축까지의 거리 r로 mr²을 구합니다. 초기 전체 관성은 0.400+2(0.004+0.0225)=0.453, 최종은 0.400+2(0.004+0.360)=1.128 kg·m²입니다.",
    eq="ω₂ = 6(0.453/1.128) ≈ 2.410 rad/s",
    correction="이 장의 0.04 kg·m²는 소수점 오기입니다. (2/5)(1)(0.1)² = 0.004 kg·m²이며 49장의 수치와 일치합니다.")

add(49, "에너지 손실을 구할 두 상태", "Problem Solving 16:57–17:30",
    "처음과 마지막에는 두 구의 반지름 방향 상대속도가 0입니다. 이 두 상태에서는 각 구의 병진 및 자체 회전 에너지와 막대의 회전 에너지를 합쳐 T=½I계ω²로 계산할 수 있습니다. 중간에 두 구가 바깥으로 미끄러질 때까지 이 표현 하나로 모든 운동에너지를 세면 안 됩니다.")

add(50, "운동에너지 변화량과 양수로 쓰는 손실량", "Problem Solving 17:09–17:54",
    "초기 운동에너지는 ½(0.453)6²=8.154 J, 최종은 ½(1.128)(2.4096)²≈3.275 J입니다. Energy lost(손실된 에너지)를 묻는 경우에는 양수 4.88 J로 씁니다.",
    eq="ΔT = T₂ − T₁ = 3.275 − 8.154 ≈ −4.88 J　　손실량 ≈ 4.88 J",
    correction="원본 전개 마지막 줄은 T₂−T₁ 옆에 두 수를 반대 순서로 적었습니다. 파란 상자의 음수는 최종값에서 초기값을 뺀 결과입니다.")

add(51, "스케이터와 회전 막대의 공통점", "Problem Solving 17:49–18:21",
    "축에서 먼 곳에 질량이 모이면 mass moment of inertia(질량관성모멘트)가 커집니다. 두 경우 모두 같은 축에 대한 외부 각충격량이 작으면 각속력이 줄어듭니다. 구가 스토퍼에서 에너지를 잃는 원인은 충돌이고, 각속력이 줄어드는 이유는 각운동량 보존과 질량 재배치입니다.")

add(52, "그룹 문제 A · 충돌 뒤 수평까지 회전하는 막대", "원본 PDF · 그룹 문제 A",
    "핀 C에 매달린 막대의 아래쪽 B에 작은 물체가 붙습니다. 문제에서 원하는 angular velocity(각속도)는 충돌 직후가 아니라 막대가 수평이 된 순간입니다. 시각을 ① 충돌 직전, ② 충돌 직후, ③ 수평으로 세분하면 적절한 법칙을 선택할 수 있습니다.")

add(53, "짧은 충돌과 이후의 회전을 분리합니다", "원본 PDF · 그룹 문제 A",
    "①→②에서는 고정점 C에 대한 angular momentum(각운동량)을 사용합니다. ②→③에서는 두 물체가 함께 돌면서 질량중심의 높이가 달라지므로 mechanical energy(역학적 에너지)를 사용합니다. 충돌 중에는 변형 손실이 있어 처음부터 끝까지 에너지 보존식 하나를 쓰지 않습니다.")

add(54, "회전 반지름은 핀에서 재야 합니다", "원본 PDF · 그룹 문제 A",
    "L은 막대 전체 길이, h는 위쪽 끝에서 핀 C까지의 거리입니다. 그래서 막대 중심 G와 C 사이 d=L/2−h=0.100 m, 아래쪽 끝 B와 C 사이 b=L−h=0.500 m입니다. 질량과 무게의 단위를 먼저 분리해 두면 관성모멘트에 N을 넣는 실수를 피할 수 있습니다.")

add(55, "핀 C에 대한 충격량–운동량도", "원본 PDF · 그룹 문제 A",
    "C에서 받은 reaction impulse(반력 충격량)는 C에 대한 모멘트가 0입니다. ①에는 정지한 막대의 운동량이 0이고, ②에는 막대의 회전과 B에 붙은 물체의 운동량이 함께 존재합니다. 충돌 동안 중력 충격량을 무시하는 짧은 시간 근사를 사용합니다.")

add(56, "막대의 각운동량을 쓰는 두 방법", "원본 PDF · 그룹 문제 A",
    "막대는 G에 대한 자체 회전 I_Gω와 G의 병진이 만드는 m v_G d로 나눠 셀 수 있습니다. v_G=dω를 넣으면 둘의 합은 (I_G+md²)ω=I_Cω입니다. 어느 방법을 택해도 B에 붙은 물체는 별도 질량입니다.",
    correction="원본 전개 중 막대의 병진 항에 보이는 v₀는 충돌 후 막대 중심의 속력 v_G를 써야 바로 다음 줄의 I_Cω로 정리됩니다.")

add(57, "붙은 지점과 막대는 같은 각속도로 돕니다", "원본 PDF · 그룹 문제 A",
    "물체가 B에 붙은 직후 B의 접선속력은 bω₂입니다. 물체의 각운동량은 질량×접선속력×반지름, 즉 m₀b²ω₂가 됩니다. 막대와 결합한 뒤에는 둘을 하나의 관성모멘트로 묶는 편이 간단합니다.",
    eq="I결합 = I_C,막대 + m₀b²")

add(58, "핀에 대한 막대 관성 계산", "원본 PDF · 그룹 문제 A",
    "균질한 가는 막대에서 I_G=mL²/12입니다. parallel-axis theorem(평행축 정리)으로 0.400+0.075=0.475 kg·m²를 얻습니다. 붙은 물체의 항까지 더한 결합 관성은 0.485 kg·m²입니다. 원본의 충돌 직후 값은 |ω₂|≈22.68 rad/s입니다.")

add(59, "수평선을 기준으로 위치에너지를 씁니다", "원본 PDF · 그룹 문제 A",
    "기준 높이를 C를 지나는 수평선에 둡니다. ②에서는 두 질량 모두 그 선 아래에 있어 V₂=−7.5537 J이고, ③에서는 둘 다 기준선과 같은 높이에 놓여 V₃=0입니다. 따라서 수평에 도달하면서 운동에너지가 7.5537 J 줄어듭니다.",
    eq="T₂ + V₂ = T₃ + V₃　　Tᵢ = ½I결합ωᵢ²",
    correction="원본은 위치에너지에는 두 질량을 포함하지만 회전 운동에너지에는 막대만의 0.475를 넣습니다. 두 항 모두 같은 계인 0.485 kg·m²를 사용합니다.")

add(60, "수평이 된 순간의 각속도", "원본 PDF · 그룹 문제 A",
    "②→③에서는 이상적인 고정 핀이 일을 하지 않으므로 위치에너지 증가량만큼 운동에너지가 감소합니다. |ω₃|=√(ω₂²−2×7.5537/0.485)≈21.98 rad/s로, 원본의 반올림 값 22.0 rad/s와 같습니다. 그림에서 아래 끝이 왼쪽으로 움직이므로 회전은 시계 방향입니다.")

add(61, "수평 위치에서의 반력은 어느 식으로 구하는가", "원본 PDF · 그룹 문제 A 개념 문항",
    "수평에 이른 특정 순간의 reaction force(반력)를 묻습니다. 힘을 시간에 대해 적분하면 충격량만 얻고, 고정 핀은 일을 하지 않아 에너지 식에는 반력이 등장하지 않습니다. 방금 구한 각속도가 그 순간의 가속도 계산에 필요합니다.")

add(62, "핀 반력에는 순간 운동방정식을 씁니다", "원본 PDF · 그룹 문제 A 해설",
    "원본 정답은 c입니다. 해당 자세에서 자유물체도를 그리고 ΣM_C=I_C,결합 α로 angular acceleration(각가속도)을 구합니다. 질량중심의 접선가속도와 법선가속도를 합해 ΣF=m a_G에 넣으면 핀 반력 두 성분을 구할 수 있습니다.")

add(63, "달라붙는 경우와 되튀는 경우", "원본 PDF · 그룹 문제 A 개념 문항",
    "Coefficient of restitution(반발계수)를 0에서 1로 바꾸면 접촉점의 충돌 후 상대속도 조건이 달라집니다. e=0일 때 썼던 ‘붙은 두 물체의 속도가 같다’는 식을 e=1에서도 그대로 쓸 수 없습니다.")

add(64, "반발계수가 달라지면 막대 직후 속도도 달라집니다", "원본 PDF · 그룹 문제 A 해설",
    "같은 입사 상태와 기하에서 원본 정답은 a입니다. 접촉점이 더 빠른 상대속도로 분리되려면 충돌 과정에서 두 물체의 운동량 변화도 커져야 합니다. 여기서 비교하는 값은 immediately after impact(충돌 직후) 막대의 각속력입니다.")

add(65, "편심 충돌의 압축 단계와 복원 단계", "Contents 2 06:23–07:43",
    "Eccentric impact(편심 충돌)에서는 접촉 법선의 작용선이 적어도 한 물체의 질량중심을 비껴가므로 충돌이 회전도 바꿀 수 있습니다. Deformation(변형) 중 두 접촉점은 서로 접근하다 최대 압축 순간에 법선속도가 같아집니다. 이어 restitution(복원)이 진행되면 두 점이 떨어져 나갑니다. 같은 것은 최대 압축 시점의 법선 성분입니다.",
    correction="65장과 66장은 P와 R 기호를 서로 일관되게 쓰지 않습니다. 압축 단계 충격량 J압축, 복원 단계 충격량 J복원으로 구별하면 두 장을 같은 정의로 읽을 수 있습니다.")

add(66, "반발계수에는 접촉점의 법선속도를 넣습니다", "Contents 2 07:35–08:39",
    "공통 법선 n을 A에서 B로 잡습니다. 충돌 전에는 A가 B에 다가가므로 (v_A−v_B)·n>0입니다. 충돌 뒤에는 분리속력 (v′_B−v′_A)·n을 씁니다. 회전하는 강체에서는 접촉점 P의 속도 v_P=v_G+ω×r_P/G를 먼저 구해야 합니다. e=0이면 직후 법선속도가 같으며, 접선 운동까지 사라지려면 부착 등 별도 조건이 필요합니다.",
    eq="e = 분리 법선속력 / 접근 법선속력 = [(v′_B−v′_A)·n] / [(v_A−v_B)·n] | 단일 법선 충돌 모형에서 e = |J복원| / |J압축|　　0 ≤ e ≤ 1")

add(67, "두 차가 한쪽 모서리에서 접촉할 때", "원본 PDF · 편심 충돌 개념 문항",
    "충돌점 P가 두 차 중심을 잇는 직선 위에 있지 않습니다. 한 차만 보면 다른 차가 가하는 충격량과 그 모멘트는 외부 항입니다. 두 차를 합쳐 보고 짧은 시간 동안 노면의 수평 충격량을 무시할 수 있는지 판단해야 합니다.")

add(68, "두 차를 합친 계의 선운동량", "원본 PDF · 편심 충돌 해설",
    "원본 정답은 b입니다. 외부 수평 충격량을 무시하면 두 차의 총 linear momentum(선운동량)은 보존됩니다. 한 차의 속도와 회전은 바뀔 수 있고, 변형이 생기므로 운동에너지 보존도 보장되지 않습니다. 등식은 충돌 직전과 직후의 벡터합 사이에 성립합니다.")

add(69, "예제 4 · 고정 핀이 있는 판의 회전과 평균 반력", "원본 PDF · 영상 풀이 없음",
    "처음 정지한 정사각형 판에 작은 질점이 충돌해 붙습니다. 원본은 판의 angular velocity(각속도)와 주어진 접촉시간 동안 핀 A의 impulsive reaction(충격 반력)을 묻습니다. 힘–시간 이력이 없으므로 구할 수 있는 반력은 구간 평균입니다.")

add(70, "각속도를 먼저, 지지반력을 나중에 구합니다", "원본 PDF · 예제 4",
    "질점과 판을 합치면 접촉 충격량이 내부에서 상쇄됩니다. 먼저 A에 대한 모멘트 식으로 각속도를 구합니다. 이후 x·y 선운동량 식에서는 미지의 핀 충격량이 그대로 남으므로 두 성분을 찾을 수 있습니다.")

add(71, "충돌 직전·직후의 운동량을 그림에서 구별합니다", "원본 PDF · 예제 4",
    "처음에 운동량을 갖는 것은 들어오는 질점입니다. 직후에는 판의 중심 G가 오른쪽으로 움직이면서 판이 A 주위로 반시계 회전합니다. 핀을 통과하는 외력의 모멘트가 0이라는 것은 핀의 힘 자체가 0이라는 뜻이 아닙니다.")

add(72, "판의 질량중심과 핀의 관성모멘트", "원본 PDF · 예제 4",
    "한 변 b인 균질 정사각형 판의 중심 수직축에 대해서는 I_G=mb²/6입니다. G와 핀 A 사이의 거리는 0.25 m이므로 I_A=I_G+m(0.25)²를 씁니다. G의 병진을 따로 세면 I_G를, 고정축 회전 하나로 묶으면 I_A를 사용합니다.",
    correction="원본 우변은 충돌 후 판의 운동량만 세는 근사입니다. 엄밀한 결합계에는 붙은 질점의 최종 각운동량도 들어갑니다. 이후 73–77장의 수치는 원본 근사에 따른 값입니다.")

add(73, "판의 각속도와 중심의 선속력", "원본 PDF · 예제 4",
    "원본 근사에서 A 기준 초기 각운동량은 4.50 kg·m²/s, 판 관성은 약 1.042 kg·m²입니다. 나누면 ω₂≈4.32 rad/s입니다. 중심 G는 반지름 0.25 m인 원을 움직이므로 v_G≈1.08 m/s입니다. 막 붙은 순간 아래쪽 G의 속도는 오른쪽입니다.")

add(74, "회전을 안 뒤 선운동량 식으로 돌아갑니다", "원본 PDF · 예제 4",
    "A 주위의 각운동량 보존식에서는 지워졌던 핀의 성분이 x와 y 식에는 남습니다. 계가 외부 지지대를 통해 수평 운동량을 교환할 수 있으므로 충돌 전후의 선운동량 차이를 계산해야 합니다.")

add(75, "음의 반력과 충격량의 단위", "원본 PDF · 예제 4",
    "오른쪽을 양으로 하면 원본 근사에서 수평 운동량 변화는 10.8−11.25=−0.45 N·s입니다. 이를 주어진 0.0006 s로 나누면 평균 수평 반력은 −750 N, 즉 왼쪽입니다. 반력을 N으로 쓸지 충격량을 N·s로 쓸지 구분합니다.",
    eq="J_A,x = ΔLₓ　　F평균,x = J_A,x / Δt")

add(76, "짧은 충돌 동안의 연직 성분", "원본 PDF · 예제 4",
    "원본의 충격 모형에서는 판 중심의 초기·최종 연직속도가 모두 0이고 무게의 충격량과 부착 질점의 최종 운동량을 생략하므로 A의 연직 충격 성분도 0입니다. 이 결과는 이후 판이 흔들릴 때의 지지반력이나 정지 상태의 무게 지지력을 뜻하지 않습니다.")

add(77, "충격 반력과 정적 하중을 비교합니다", "원본 PDF · 예제 4",
    "같은 impulse(충격량)라면 전달 시간이 짧을수록 평균 힘의 크기가 커집니다. 계산 결과를 판의 weight(무게)와 비교해 해석할 때는 질량 kg을 mg로 환산합니다.",
    correction="원본의 배수 설명은 75장의 값과 일치하지 않습니다. 판 무게는 약 98.1 N이므로 평균 수평 반력 750 N은 약 7.65배입니다. 원본에 적힌 두 배수 대신 계산에 사용한 수치를 기준으로 읽습니다.")

add(78, "예제 5 · 구가 핀 막대에 부딪혀 되튈 때", "Problem Solving 18:21–19:27 · 영상의 네 번째 예제",
    "질량 2 kg인 구가 오른쪽 5 m/s로 움직여 길이 1.2 m, 질량 8 kg인 막대의 아래 끝 B에 충돌합니다. 막대는 A에 매달려 정지해 있고 coefficient of restitution(반발계수)는 0.8입니다. 구와 막대는 분리되므로 직후에 같은 속도로 묶을 수 없습니다.")

add(79, "두 미지수에는 서로 독립인 두 관계가 필요합니다", "Problem Solving 19:27–20:10",
    "미지수는 막대의 각속도 ω′와 구의 선속도 v′ₛ입니다. 첫 식은 결합계의 A 기준 각운동량, 둘째 식은 B와 구 접촉점의 법선 상대속도입니다. 핀 반력이 있으므로 두 물체의 수평 선운동량을 보존시켜 두 번째 식을 대신할 수 없습니다.")

add(80, "막대 중심의 반지름과 끝점의 반지름", "Problem Solving 20:10–21:20",
    "각운동량을 쓸 때 G의 속력은 0.6ω′이고, 구의 운동량에 곱하는 기준점 A까지의 수직거리는 1.2 m입니다. 중심축에 대한 I_G=(1/12)(8)(1.2²)=0.96 kg·m²입니다. 판처럼 중심에 집중한 질점으로 막대를 대체하면 이 자체 회전 항이 빠집니다.",
    eq="I_A = I_G + m(0.6)² = 3.84 kg·m²")

add(81, "각운동량 보존으로 얻는 첫 식", "Problem Solving 21:02–21:40",
    "오른쪽과 반시계를 양으로 정합니다. 처음에는 구만 움직이므로 A에 대한 각운동량은 2×5×1.2=12 kg·m²/s입니다. 직후에는 구의 2.4v′ₛ와 막대의 3.84ω′를 더합니다. 이 식 하나만으로는 각각의 최종 속도를 정할 수 없습니다.",
    eq="12 = 2.4v′ₛ + 3.84ω′")

add(82, "접촉점 속도를 넣어 두 식을 함께 풉니다", "Problem Solving 21:40–22:12",
    "B의 직후 속력은 1.2ω′입니다. 분리속력은 v′_B−v′ₛ=0.8(5)=4이므로 v′ₛ=1.2ω′−4입니다. 이를 81장의 식에 넣으면 21.6=6.72ω′입니다. 막대는 반시계 방향으로 돌고, 구는 왼쪽으로 되튑니다.",
    eq="ω′ = 3.214 rad/s　　v′ₛ = −0.143 m/s",
    correction="원본 첫 상대속도 식은 충돌 전 두 항의 순서가 뒤집혀 있습니다. 분리속력 v′_B−v′ₛ에 대응하는 접근속력은 vₛ−v_B입니다. 다음 줄의 수치 대입은 맞습니다.")

add(83, "각운동량 식에서 구하는 두 물리량", "Problem Solving 22:09–22:32",
    "강체 중심의 병진과 회전을 고정축 식으로 합치면 막대에는 ω′ 하나만 남고, 구에는 독립적인 v′ₛ가 남습니다. A를 기준으로 잡은 이유는 미지의 지지 충격량이 A를 통과하기 때문입니다.",
    correction="원본의 마지막 ‘velocity of the rod’는 구의 속도 v′ₛ를 가리킵니다. 막대에서는 각속도를, 구에서는 선속도를 구합니다.")

add(84, "반발계수 식으로 결과 검산", "Problem Solving 22:32–22:49",
    "B의 직후 속력은 약 3.857 m/s이고 구는 −0.143 m/s입니다. 두 점의 분리속력은 3.857−(−0.143)=4.00 m/s로, 충돌 전 접근속력 5.00 m/s의 0.8배입니다. 질량중심 속력 0.6ω′를 대신 넣으면 이 검산이 성립하지 않습니다.")

add(85, "음의 부호는 구가 되튀었다는 뜻입니다", "Problem Solving 22:49–23:30",
    "속력은 음수가 될 수 없지만 한 축의 velocity component(속도 성분)는 음수가 될 수 있습니다. 오른쪽을 양으로 두었으므로 v′ₛ=−0.143 m/s는 ‘속력 0.143 m/s로 왼쪽’이라는 뜻입니다. 핀이 수평 충격량을 주는 문제라 양쪽 물체의 선운동량 합이 일정할 필요는 없습니다.")

add(86, "예제 6 · 상자가 턱을 넘기 위한 최소 속력", "원본 PDF · 영상 풀이 없음",
    "한 변이 a인 정사각형 상자가 15° 기울어진 컨베이어를 따라 내려가다 모서리가 고정점 B에 걸립니다. 원본은 perfectly plastic impact(완전 소성 충돌) 후 이 모서리가 B에 남아 상자가 회전한다고 가정합니다. 중심 G가 B 바로 위까지 올라갈 수 있는 최초 속력의 경곗값을 구합니다.")

add(87, "넘어갈 수 있는 경계 상태를 정의합니다", "원본 PDF · 예제 6",
    "① 충돌 전 병진, ② 충돌 직후 B 주위 회전, ③ G가 B 바로 위인 상태로 나눕니다. ①→②에서는 각운동량, ②→③에서는 에너지를 씁니다. Minimum speed(최소 속력)의 임계조건은 ③에서 각속도가 0으로 가는 것입니다. 실제로 넘어가는 속도는 이 경곗값을 조금 웃돌아야 합니다.")

add(88, "충돌 순간에는 턱 B의 충격량을 지웁니다", "원본 PDF · 예제 6",
    "B를 지나는 지지 충격량은 B에 대한 각충격량이 없습니다. 충돌 전 상자는 병진만 하므로 H_B,₁은 중심의 운동량과 그 작용선까지의 수직거리로 구합니다. 충돌 직후에는 B에 모서리가 걸려 fixed-axis rotation(고정축 회전)이 됩니다.")

add(89, "충돌 전 속력과 충돌 후 각속력을 연결합니다", "원본 PDF · 예제 6",
    "입사속도는 상자 한 변과 평행하므로 B에서 운동량 작용선까지의 수직거리는 a/2입니다. B에서 중심까지의 거리는 반 대각선 a/√2입니다. 따라서 I_B=ma²/6+m(a/√2)²=(2/3)ma²이고, 두 거리의 역할은 서로 다릅니다.",
    eq="m v₁(a/2) = I_Bω₂　⇒　v₁ = (4/3)aω₂")

add(90, "질량중심이 올라가야 할 높이를 구합니다", "원본 PDF · 예제 6",
    "충돌 직후 BG는 수평선과 45°+15°=60°를 이룹니다. 초기 높이는 h₂=(a/√2)sin60°, 최고점은 h₃=a/√2입니다. 충돌 직후 운동에너지 ½I_Bω₂²가 증가하는 중력 위치에너지 mg(h₃−h₂)를 정확히 감당하는 경우가 임계 상태입니다.",
    eq="T₂ = ⅓ma²ω₂²　　h₃ − h₂ = (a/√2)(1−sin60°)")

add(91, "최소 컨베이어 속력과 반올림", "원본 PDF · 예제 6",
    "ω₂²=3g(h₃−h₂)/a²를 구한 뒤 제곱근을 취해 v₁=(4/3)aω₂에 넣습니다. 정확한 기하로 계산하면 v₁≈0.71081√(ga)이고 원본은 중간 높이를 0.707a와 0.612a로 반올림해 0.712√(ga)로 표시합니다. 두 경우 모두 단위는 m/s입니다.",
    eq="ω₂² ≈ 0.2842 g/a　　v₁,임계 ≈ 0.711√(ga)",
    correction="원본 첫 계산 줄은 ω₂²와 제곱근을 그대로 연결합니다. ω₂²의 단위는 s⁻², 그 제곱근인 ω₂의 단위는 rad/s입니다.")

add(92, "충돌 뒤 지지력을 묻는 경우", "원본 PDF · 예제 6",
    "최소 속력에는 두 상태 사이의 에너지 비교로 충분합니다. 특정 자세에서 턱의 reaction force(반력)를 구하려면 그 순간의 각속도·각가속도와 중심 가속도를 사용해 자유물체도에서 ΣF=m a_G, ΣM_B=I_Bα를 풀어야 합니다. 충돌 구간의 평균 힘과 충돌이 끝난 직후의 지지력도 다른 물리량입니다.")

add(93, "그룹 문제 B · 떨어진 구를 받아 회전하는 판", "원본 PDF · 그룹 문제 B",
    "정지한 8 kg 판에 매달린 컵 C′로 2 kg 구가 떨어져 붙습니다. 그림에서 구는 핀 A보다 0.25 m 위에서 출발하고 컵은 A보다 0.25 m 아래입니다. 구의 낙하선은 A 오른쪽으로 0.20 m 떨어져 있습니다. 물음은 immediately after impact(충돌 직후)의 판 각속도입니다.")

add(94, "낙하, 부착, 상승 단계에서 보존량을 선택합니다", "원본 PDF · 그룹 문제 B",
    "컵에 닿기 전 구에는 자유낙하 또는 일–에너지를, 컵에 붙는 순간에는 A 기준 결합계의 각운동량을 씁니다. 붙은 뒤 얼마나 높이 올라가는지까지 물으면 다시 일–에너지로 전환합니다. 낙하 시작부터 최고점까지의 역학적 에너지를 한 번에 보존시킬 수는 없습니다.")

add(95, "0.250 m와 실제 낙하거리를 구별합니다", "원본 PDF · 그룹 문제 B",
    "도면의 두 연직 길이는 A의 높이를 기준으로 위·아래 각각 0.250 m입니다. 구가 내려오는 거리는 두 길이의 합입니다. 낙하속력을 구할 때에는 이 합을, 판 중심 또는 컵의 높이를 나타낼 때에는 각각의 길이를 써야 합니다.",
    correction="Given 표의 0.250 m를 전체 낙하거리로 쓰면 98장의 풀이와 어긋납니다. Find에 적힌 회전각은 93장의 각속도 문제에서 확장된 질문이며 102–103장에서 다룹니다.")

add(96, "핀 지지판과 구를 합친 운동량도", "원본 PDF · 그룹 문제 B",
    "직전에는 떨어지는 구만 운동량을 갖습니다. 직후에는 판이 회전하고 구도 컵 속에서 함께 움직입니다. 핀의 두 반력 충격량은 선운동량을 바꾸지만 A에 대한 angular impulse(각충격량)는 만들지 않습니다. 구를 컵 위치의 질점으로 다루는 것이 원본의 모형입니다.")

add(97, "처음의 모멘트팔과 나중의 회전 반지름", "원본 PDF · 그룹 문제 B",
    "충돌 전 구의 운동량은 수직이므로 A에서 그 작용선까지의 수평거리 0.20 m를 곱합니다. 충돌 후 구의 속도는 AC′에 수직이어서 팔의 길이는 AC′ 전체입니다. 판은 I_A,판ω₂로 한꺼번에 나타낼 수 있습니다.",
    eq="mₛv₁(0.20) = [I_A,판 + mₛ(AC′)²] |ω₂|",
    correction="오른쪽 두 판 항 아래의 ‘before impact’는 충돌 후를 가리킵니다. 판은 처음 정지해 있습니다.")

add(98, "정지에서 0.500 m 낙하한 구의 속력", "원본 PDF · 그룹 문제 B",
    "공기저항을 무시하면 mₛgΔh=½mₛv₁²입니다. Δh=0.250+0.250=0.500 m, 따라서 v₁=√[2(9.81)(0.500)]=3.132 m/s 아래입니다. 각운동량 방향은 핀 오른쪽에서 아래로 내려오는 그림을 따라 시계 방향입니다.")

add(99, "컵의 속도는 핀과 컵을 잇는 선에 수직입니다", "원본 PDF · 그룹 문제 B",
    "핀에서 컵까지는 오른쪽 0.20 m, 아래쪽 0.25 m입니다. 직각삼각형에서 AC′=√(0.20²+0.25²)=0.32016 m입니다. 구가 붙은 뒤 속력은 v₂=0.32016|ω₂|이며, 충돌 전과 달리 순수 연직속도가 아닙니다.")

add(100, "판 하나의 관성과 결합 관성", "원본 PDF · 그룹 문제 B",
    "정사각형 판의 중심축 관성 I_G=8(0.50²)/6=0.3333 kg·m²에 평행축 항 8(0.25²)=0.5000을 더합니다. 구가 더하는 항은 2(0.20²+0.25²)=0.2050입니다. 따라서 핀에 대한 판과 구의 총 관성은 1.0383 kg·m²입니다.")

add(101, "충돌 직후 판과 구의 각속도", "원본 PDF · 그룹 문제 B",
    "시계 방향의 초기 각운동량 크기는 2×3.1321×0.20=1.25284 kg·m²/s입니다. 이를 결합 관성으로 나누면 각속력 1.207 rad/s입니다. 각운동량 식을 썼으므로 이 값과 다음 장의 에너지 해석 사이에 충돌 손실을 다시 뺄 필요가 없습니다.",
    eq="|ω₂| = 1.25284 / 1.03833 ≈ 1.207 rad/s (시계 방향)")

add(102, "충돌 뒤 판이 어디까지 올라가는가", "원본 PDF · 그룹 문제 B 개념 문항",
    "이제 구가 붙은 뒤부터 첫 번째 최고점까지를 봅니다. 이상적인 핀과 강체를 가정하면 초기 회전 운동에너지가 결합계의 위치에너지 증가로 바뀝니다. 판 중심 G와 옆에 붙은 구의 높이는 일반적으로 서로 다르게 변합니다.")

add(103, "최고점의 에너지식과 회전각", "원본 PDF · 그룹 문제 B 해설",
    "정답은 b입니다. 첫 번째 최고점에서 T최종=0이므로 ½I_A,결합ω₂²를 두 물체의 위치에너지 증가량 합과 같게 놓습니다. 시험용 보강으로 시계 방향 각도 θ를 처음 수직인 자세에서 재면, 결합 질량중심은 처음에 핀 오른쪽 0.040 m, 아래쪽 0.250 m입니다. 이 편심을 반영하면 초기 자세에서 첫 정지점까지 θ≈26.0°입니다.",
    eq="T₂ ≈ 0.756 J　　0.756 = 10g[0.250(1−cosθ) − 0.040 sinθ]")

add(104, "낙하 위치를 핀 가까이 옮깁니다", "원본 PDF · 그룹 문제 B 개념 문항",
    "낙하 높이가 같으면 접촉 직전 구의 속력도 같습니다. 하지만 수평거리 x를 0.20 m에서 0.10 m로 줄이면 입사 angular momentum(각운동량)과 직후 결합 관성이 함께 변합니다. 두 변화를 모두 반영해야 어느 각속력이 더 작은지 판정할 수 있습니다.")

add(105, "수평거리가 절반일 때의 각속도", "원본 PDF · 그룹 문제 B 해설",
    "정답은 b, 직후 각속력이 더 작아집니다. 시험용 보강으로 x=0.10 m를 대입하면 분자는 2(3.132)(0.10)=0.6264, 분모는 0.8333+2(0.10²+0.25²)=0.9783입니다. 결과는 약 0.640 rad/s로 원래의 1.207 rad/s보다 작습니다. 정확히 절반이 아닌 이유는 결합 관성도 줄었기 때문입니다.")

add(106, "참고문헌", "원본 참고문헌",
    "Beer, Johnston, Cornwell, Self, Sanghi, <em>Vector Mechanics for Engineers: Dynamics</em>, 12판, Chapter 17.",
    role="References")

summary = ''.join([
    card('충돌을 보는 시간창을 먼저 정합니다',
         '당구공이 큐를 떠나기까지 힘은 매 순간 달라집니다. 그래도 힘–시간 그래프 아래의 면적, 즉 impulse(충격량)를 알면 운동량이 얼마나 바뀌었는지 알 수 있습니다. 힘의 크기를 묻는다면 평균값인지 순간값인지 구별합니다. J/Δt는 평균 힘이며, 힘의 최댓값은 시간에 따른 파형이 있어야 구할 수 있습니다.',
         formula('L₂ − L₁ = ∫₁² ΣF외 dt　　H_O,₂ − H_O,₁ = ∫₁² ΣM_O dt')),
    card('강체에는 병진 운동량과 회전 운동량이 함께 있습니다',
         '질량 m인 강체의 linear momentum(선운동량)은 m v_G입니다. 중심 G가 정지한 채 물체가 돌면 선운동량은 0이어도 angular momentum(각운동량) I_Gω가 남습니다. 고정점 O에서 볼 때는 G 자체가 이동하여 생기는 r_G/O × m v_G도 더합니다. 강체가 O를 중심으로만 회전하면 이 합이 I_Oω가 됩니다.',
         '힘을 G에 가하면 선운동량은 변하지만 그 힘에 의한 G 기준 각충격량은 0입니다. 같은 충격량을 옆으로 비켜 가하게 하면 모멘트팔이 생겨 회전까지 달라집니다.'),
    card('보존식을 쓰기 전에 계의 경계와 기준점을 선택합니다',
         '구와 막대를 합치면 접촉점에서 주고받는 충격량은 내부 항으로 상쇄됩니다. 핀이 바깥에서 잡아 주는 막대라면 지지 충격량은 여전히 외부 항입니다. 따라서 두 물체를 합쳤다는 이유만으로 선운동량이 보존되지는 않습니다. 반면 고정 핀 A를 기준점으로 삼으면 이 힘의 모멘트팔은 0입니다. 다른 외부 각충격량도 무시할 수 있을 때 H_A는 보존됩니다.',
         '운동량도에서는 왼쪽에 직전의 m v_G와 I_Gω를, 가운데에 외부 충격량을, 오른쪽에 직후의 운동량을 놓습니다. 접촉력을 구해야 한다면 두 물체를 분리합니다. 기어 예제에서는 두 기어를 분리해야 이 사이의 힘 46.2 N을 구할 수 있습니다.'),
    card('붙는 충돌과 되튀는 충돌은 두 번째 식이 다릅니다',
         'Eccentric impact(편심 충돌)에서는 접촉 법선이 질량중심을 비껴가 회전이 생길 수 있습니다. Coefficient of restitution(반발계수) e는 접촉점끼리 법선 방향으로 멀어지는 속력을 가까워졌던 속력으로 나눈 값입니다. 최대 압축 순간에는 두 점의 법선속도가 같습니다. e=0이면 분리 법선속력이 0이고, e=1이면 접근·분리 법선속력이 같습니다. 강의의 매끄러운 단일 접촉 모형에서 0 &lt; e &lt; 1은 부분적인 복원을 뜻합니다.',
         '막대 끝 B에서 충돌하면 반발식에 넣을 선속력은 AB·ω입니다. 중심 G의 AG·ω는 운동량을 계산할 때 쓰는 별개의 값입니다. 예제 5에서는 이 차이로부터 막대 3.21 rad/s, 구 0.143 m/s 왼쪽이라는 두 결과가 함께 나옵니다.'),
    card('두 순간 사이에 마찰이 계속 작용하는 문제에도 적용합니다',
         '균질 구가 회전 없이 미끄러지기 시작하면 kinetic friction(운동마찰력)은 중심 속력을 줄이는 동시에 회전을 키웁니다. 시계 방향의 각속력 크기를 ω로 쓰면 v_G=v₁−μₖgt, ω=5μₖgt/(2r)입니다. 접점의 지면 기준 속도 v_G−rω가 처음 0이 될 때 pure rolling(순수 구름)이 시작됩니다. 식을 풀면 t₂=2v₁/(7μₖg), 중심 속력은 5v₁/7입니다.'),
    card('충돌 구간이 끝나면 다음 운동에 맞는 법칙으로 바꿉니다',
         'Perfectly plastic impact(완전 소성 충돌)에서는 같은 축에 대한 각운동량이 보존되어도 운동에너지는 줄 수 있습니다. 충돌 전 에너지를 그대로 충돌 후에 쓰면 속력을 크게 잡게 됩니다. 충돌 직후 속력을 먼저 구한 뒤, 이상적인 핀에 매달린 물체가 중력 아래에서 올라가는 구간에만 T₂+V₂=T₃+V₃를 적용합니다. 최고점 또는 전도 임계상태에서는 마지막 각속도가 0입니다.',
         '한편 반력을 묻는다면 시점을 보십시오. 충돌 중 평균 반력은 운동량 변화와 Δt를 사용합니다. 충돌이 끝난 뒤 특정 자세에서의 반력은 자유물체도와 순간 가속도로 구합니다.'),
    card('문제 유형별 풀이 찾아보기',
         '<a href="#slide-29">맞물린 기어</a> · <a href="#slide-34">미끄러지던 구</a> · <a href="#slide-44">회전 막대 위 두 구</a> · <a href="#slide-52">수평까지 회전하는 막대</a>',
         '<a href="#slide-69">핀 지지판의 평균 반력</a> · <a href="#slide-78">되튀는 구와 막대</a> · <a href="#slide-86">컨베이어 상자의 임계 속력</a> · <a href="#slide-93">낙하 구와 컵이 달린 판</a>'),
])

roadmap = '''<section class="editorial-section section-divider" id="course-roadmap" aria-labelledby="roadmap-title">
<p class="section-kicker">Summary video · Next lecture</p>
<h2 class="section-title" id="roadmap-title">Summary 영상 후반 · 자이로스코프 운동</h2>
<p class="section-lead">00:17–00:44의 강체 충돌과 반발계수 복습은 핵심 개념 요약에 반영했습니다. 00:46부터는 회전축 자체의 방향이 달라지는 운동으로 주제가 바뀝니다.</p>
</section>
<section class="editorial-section" id="roadmap-detail" aria-labelledby="roadmap-detail-title">
<p class="section-kicker">Course roadmap</p><h2 class="section-title" id="roadmap-detail-title">회전축이 움직일 때의 각운동량</h2>
<div class="card"><p>녹화본은 gyroscopic motion(자이로스코프 운동)과 precession(세차 운동)을 예고합니다. 현재 강의 목록에서는 <a href="lecture16.html">렉쳐 16 자이로스코프 운동</a>이 12주차 추가 강의로 배치되어 있고 날짜는 미기재입니다.</p></div></section>'''

exams = [
    ('State the impulse–momentum principle for a rigid body in plane motion.',
     'The net external impulse equals the change in linear momentum. About a fixed point, the net external angular impulse equals the change in angular momentum.',
     'net external impulse(알짜 외부 충격량)와 net external angular impulse(알짜 외부 각충격량)를 구분합니다. 각운동량에는 기준점을 명시합니다.'),
    ('Why is angular momentum conserved about the hinge during the impact?',
     'The hinge impulse passes through the hinge and has zero moment about it. The angular impulse of gravity is negligible over the short impact interval.',
     'passes through the hinge(힌지를 통과한다)와 negligible over the interval(그 구간에서 무시할 수 있다)가 두 가지 근거입니다.'),
    ('Does a zero moment about the pin imply a zero pin reaction?',
     'No. A nonzero reaction can have a zero moment arm about the pin. The reaction impulse can still change the linear momentum of the system.',
     'moment arm(모멘트팔)이 0이어도 reaction impulse(반력 충격량)는 선운동량을 바꿀 수 있습니다.'),
    ('Which velocities enter the coefficient of restitution?',
     'Use the normal components of the velocities of the two contacting points. Divide their relative speed of separation by their relative speed of approach.',
     'normal components(법선 성분), contacting points(접촉점), separation(분리), approach(접근)를 사용합니다.'),
    ('When does the sphere start rolling without slipping?',
     'Rolling without slipping begins when the velocity of the contact point relative to the ground becomes zero. At that instant the center speed equals the radius times the angular speed.',
     'relative to the ground(지면에 대하여)라는 기준을 명시합니다. 이때 구 전체가 정지하는 것은 아닙니다.'),
    ('Why does a rotating system slow down when its masses move outward?',
     'With negligible external angular impulse about the axis, angular momentum is conserved. Moving mass farther from the axis increases the moment of inertia, so the angular speed decreases.',
     'move outward(바깥으로 이동하다)는 moment of inertia(질량관성모멘트)를 늘립니다. 외부 각충격량에 대한 조건도 함께 씁니다.'),
    ('Explain how to find the minimum speed needed to tip the package.',
     'Use angular momentum about the corner during impact. Then use energy conservation for the subsequent rotation, with zero angular speed when the mass center reaches the position directly above the corner.',
     'during impact(충돌 중)와 subsequent rotation(이후 회전)을 구분하고 임계상태가 어디인지 답합니다.'),
    ('How would you obtain the average horizontal reaction during impact?',
     'Apply the horizontal linear impulse–momentum equation to the selected system. Subtract other known external impulses and divide the remaining reaction impulse by the contact duration.',
     'average reaction(평균 반력)의 단위는 N, impulse(충격량)의 단위는 N·s입니다.'),
]

glossary = [
    ('impulse(충격량)', '힘을 작용시간에 대해 적분한 벡터. 힘–시간 그래프의 부호 있는 면적입니다.'),
    ('angular impulse(각충격량)', '기준점에 대한 외력 모멘트의 시간 적분. 단위는 N·m·s입니다.'),
    ('linear momentum(선운동량)', '계의 총질량과 질량중심 속도의 곱입니다.'),
    ('angular momentum(각운동량)', '기준점에서 본 입자 운동량의 모멘트 합. 평면 강체의 중심에서는 I_Gω입니다.'),
    ('line of impact(충돌선)', '접촉점의 공통 법선 방향. 반발계수에서 속도를 이 방향으로 투영합니다.'),
    ('eccentric impact(편심 충돌)', '충돌선이 적어도 한 물체의 질량중심을 지나지 않는 충돌입니다.'),
    ('point of contact(접촉점)', '두 물체가 순간적으로 닿는 위치. 회전하면 그 속도는 질량중심 속도와 다를 수 있습니다.'),
    ('coefficient of restitution(반발계수)', '접촉점들의 접근 법선속력에 대한 분리 법선속력의 비입니다.'),
    ('perfectly plastic / perfectly elastic(완전 소성 / 완전 탄성)', '강의의 법선 충돌 모형에서 각각 e=0과 e=1인 두 극한입니다.'),
    ('moment arm(모멘트팔)', '기준점에서 힘 또는 운동량의 작용선까지 내린 수직거리입니다.'),
    ('radius of gyration(회전반경)', '질량 m의 특정 축에 대한 관성모멘트를 I=mk²로 나타낼 때의 k입니다.'),
    ('sliding / rolling without slipping(미끄러짐 / 미끄럼 없는 구름)', '접점의 두 물체 사이 상대속도가 각각 0이 아닌 상태와 0인 상태입니다.'),
    ('immediately before / after impact(충돌 직전 / 직후)', '충돌 시작 바로 전과 끝난 바로 뒤의 운동 상태를 가리킵니다.'),
    ('initially at rest / becomes embedded(처음에 정지한 / 박혀 함께 움직이는)', '초기 속도가 0인 조건과 접촉 후 함께 움직이는 구속 조건입니다.'),
    ('determine / derive / neglect(구하라 / 유도하라 / 무시하라)', '수치·방향을 구할지, 식의 유도를 보일지, 어떤 효과를 생략할지 알려 주는 시험 표현입니다.'),
]

audit = [
    ('Overview 00:17–00:31', 'Q', '당구 상황에서 공을 치는 cue(큐)를 가리킵니다.'),
    ('Contents 1 00:17–00:56', 'pet, rigid parties, in-person momentum', '야구 bat(배트), rigid bodies(강체), impulse and momentum(충격량과 운동량)으로 읽습니다.'),
    ('Contents 1 02:04–03:50', 'mess Center / math Center', '기호 G가 표시된 mass center(질량중심)입니다.'),
    ('Contents 2 03:52–05:14', 'energy is maintained', '스케이터의 팔 자세 변화에서 보존 조건이 주어진 물리량은 수직축 각운동량입니다.'),
    ('Problem Solving 06:20–07:15', 'sleeping at the contact', '바닥에 대해 접점이 움직이는 slipping(미끄러짐)입니다.'),
    ('Problem Solving 18:21 이후', 'sample problem number four, point O', '구와 핀 막대 충돌은 PDF 예제 5입니다. 그림과 방정식의 고정점은 A입니다.'),
    ('원본 22, 47–50장', '결합계 운동량, 구 두 개의 계수와 소수점', '각 슬라이드 바로 아래에 생략된 구 항, Iₛ=0.004 kg·m², 운동에너지 변화량의 부호를 표시했습니다.'),
    ('원본 56, 59, 65–66장', '중심 속도, 결합 관성, 압축·복원 기호', '속도는 해당 물체의 중심에서, 관성은 선택한 계 전체에서 평가합니다. 반발계수는 복원/압축 순서입니다.'),
    ('원본 72–77, 82–83장', '판 근사, 반력 배수, 상대속도 순서', '판의 최종 운동량만 사용한 원본 근사와 구·막대 접촉속도의 부호를 해당 예제에 명시했습니다.'),
    ('원본 91, 95, 97장', '각속도 제곱, 도면의 낙차, 초기·최종 표시', '제곱근의 단위, 총 낙차 0.500 m, 판의 직후 운동량을 식과 도면으로 확인했습니다.'),
]

def fill(template, values):
    return re.sub(r'\{\{([^{}]+)\}\}', lambda match: values[match[1]], template)


def evidence_link(evidence):
    for label, video in VIDEOS:
        match = re.match(re.escape(label) + r' (\d+):(\d{2})', evidence)
        if match:
            seconds = 60 * int(match[1]) + int(match[2])
            return (f'<a href="https://www.youtube.com/watch?v={video}&amp;t={seconds}s" '
                    f'target="_blank" rel="noreferrer">{escape(evidence)}</a>')
    return escape(evidence)


def build():
    template = (SITE / 'templates/lecture-page.template.html').read_text(encoding='utf-8')
    template = re.sub(r'\s*<!--[\s\S]*?-->', '', template)
    slide = re.search(r'<section class="source-section"[\s\S]*?</section>', template).group()
    assert len(slides) == 106
    sections = []
    for number, (title, evidence, blocks, role) in enumerate(slides, 1):
        sections.append(fill(slide, dict(
            NN=f'{number:02d}', SLIDE_ROLE=role, SLIDE_HEADING=title,
            LECTURE_SLUG='lecture15', DESCRIPTIVE_ALT_TEXT=escape(f'Lecture 15 원본 {number}장 · {title}'),
            CURRENT_PAGE=str(number), PAGE_COUNT='106', TRANSCRIPT_TIME_OR_SLIDE_ROLE=evidence_link(evidence),
            SLIDE_EXPLANATION_BLOCKS=blocks,
        )))
    template = template.replace(slide, '\n\n'.join(sections))
    exam = re.search(r'<div class="exam-card">[\s\S]*?</p>\s*</div>', template).group()
    template = template.replace(exam, '\n'.join(fill(exam, dict(
        EXAM_QUESTION=q, MODEL_ANSWER=escape(a), KOREAN_ANSWER_EXPLANATION=ko,
    )) for q, a, ko in exams))
    toc = [('overview', '전체 개요'), ('concept-map', '개념 지도'), ('concept-summary', '핵심 개념 요약')]
    toc += [(f'slide-{i:02d}', f'{i:02d} · {row[0]}') for i, row in enumerate(slides, 1)]
    toc += [('course-roadmap', 'Summary · 자이로스코프 예고'), ('exam-english', '시험 영어'),
            ('glossary', '용어집'), ('asr-log', '원본·자막 교정'), ('sources', '출처 및 강의 영상')]
    pdf = 'https://github.com/leejinh0225/MC2103-Dynamics/raw/refs/heads/main/2026FA_Dynamics/lecture_notes/lecture15_note.pdf'
    sources = f'<ul class="plain-list"><li><a href="{pdf}">Lecture 15 원본 PDF</a> · 15주차 · 2026-12-09 강의 일정 · 106장</li>'
    transcript_base = 'https://github.com/leejinh0225/MC2103-Dynamics/blob/main/2026FA_Dynamics/transcripts/lecture15/'
    for (label, vid), filename in zip(VIDEOS, ('overview', 'contents1', 'contents2', 'problem_solving', 'summary')):
        sources += (f'<li><a href="https://www.youtube.com/watch?v={vid}" target="_blank" rel="noreferrer">{label} 영상</a>'
                    f' · <a href="{transcript_base}{filename}.txt">{label} 영어 원문 자막</a></li>')
    sources += ('</ul><p>원본 PDF와 영어 자동생성 자막 5편을 대조했습니다. 문제 번호는 PDF 순서입니다. '
                '영상은 예제 1·2·3·5를 다루며 예제 4·6과 두 그룹 문제는 PDF의 도면과 식을 바탕으로 풀었습니다. '
                '65–66장의 편심 충돌 설명은 Contents 2의 06:23–08:39에 해당합니다.</p>'
                '<p>시험용 보강에는 원본 식의 부호·단위 검산, 컨베이어 임계속도의 반올림 비교, '
                '컵이 달린 판의 최대 회전각과 낙하 위치 변화 계산이 포함됩니다. '
                '이전 단원의 에너지 원리는 <a href="lecture14.html#concept-summary">렉쳐 14 핵심 개념 요약</a>에서 볼 수 있습니다.</p>')
    template = fill(template, dict(
        LECTURE_NUMBER='Lecture 15', LECTURE_TITLE='Impulse and Momentum Principle in Planar Motion',
        ONE_SENTENCE_DESCRIPTION='평면 강체의 선충격량·각충격량, 각운동량 보존과 편심 충돌을 원본 슬라이드 106장과 여덟 문제로 설명하는 한국어 학습 노트',
        WEEK='Week 15', DATE_OR_날짜_미기재='2026-12-09 (강의 일정)', PAGE_COUNT='106',
        LECTURE_PROMISE='공이 막대 끝을 치면 막대는 회전하고 공은 되튈 수 있습니다. 핀의 반력이 작용하는데도 어떤 운동량은 보존되는 이유를 살펴보고, 충돌 직후의 속도와 이후 도달하는 높이를 구합니다.',
        VIDEO_SET='Overview · Contents 1·2 · Problem Solving · Summary',
        ALL_CONTENTS_AND_PROBLEM_SOLVING_BUTTONS='\n'.join(
            f'<a class="button button--primary" href="https://www.youtube.com/watch?v={vid}" target="_blank" rel="noreferrer">{label} 영상 열기</a>'
            for label, vid in VIDEOS[1:4]),
        ORIGINAL_PDF_URL=pdf, LECTURE_NOTE_FILENAME='lecture15_note.pdf',
        CORE_RELATIONSHIP_HEADLINE='핀은 밀어도, 그 핀 주위로는 돌리지 못합니다',
        CORE_RELATIONSHIP_EXPLANATION='막대 끝에 공이 닿는 짧은 순간, 지지대는 막대를 밀어 계 전체의 선운동량을 바꿀 수 있습니다. 그러나 그 힘은 핀을 통과하므로 핀에 대한 모멘트는 0입니다. 무엇을 한 계로 묶고 어느 점에서 회전을 바라보는지가 충돌 문제의 출발점입니다.',
        CONCEPT_MAP_HEADLINE='계와 기준점을 정하고, 접촉점 속도로 식을 닫습니다',
        CONCEPT_MAP_BLOCKS='<div class="grid-3">' +
            card('어느 힘을 남길까','한 물체를 고립시키면 접촉력이 외부에 남습니다. 두 물체를 묶으면 내부 접촉 충격량 쌍이 상쇄됩니다.') +
            card('어느 점에 대해 돌까','고정 핀을 기준으로 각운동량을 쓰면 미지의 핀 반력은 모멘트팔이 0이 되어 식에서 사라집니다.') +
            card('붙을까, 분리될까','충돌점의 법선 상대속도와 반발계수를 사용합니다. 부착 뒤의 상승 구간에서는 역학적 에너지로 바꿉니다.') + '</div>',
        STANDALONE_CONCEPT_SUMMARY=summary, DISTINCT_SUMMARY_VIDEO_SECTION_IF_NEEDED=roadmap,
        EXAM_SECTION_TITLE='충돌 전후의 보존 조건을 설명하는 영어 답안',
        BILINGUAL_GLOSSARY_TABLE=table(['영어(한국어)', '뜻과 쓰임'], glossary),
        AUDIT_SECTION_TITLE='원본 수식과 영어 자막의 교정 근거',
        ASR_CORRECTION_TABLE=table(['위치', '원문 또는 쟁점', '채택한 해석과 근거'], audit),
        SOURCE_LIST_AND_PROVENANCE_NOTE=sources,
        TABLE_OF_CONTENTS_LINKS=''.join(f'<li><a href="#{key}">{label}</a></li>' for key, label in toc),
    ))
    template = template.replace('이 부분만 읽어도 렉처의 핵심 정의, 개념 관계, 가정과 풀이 흐름을 이해할 수 있도록 작성합니다.',
                                '외부 충격량, 기준점에 대한 각충격량, 접촉점의 상대속도를 차례로 살펴보면 어떤 양을 보존시킬 수 있는지 판단할 수 있습니다.')
    parts = re.split(r'(<[^>]+>)', template)
    for i in range(0, len(parts), 2):
        parts[i] = re.sub(r'([A-Za-z]′?)_([A-Za-zᵢ]+(?:/[A-Za-z]+)?(?:,(?:막대|판|결합))?)', r'\1<sub>\2</sub>', parts[i])
        parts[i] = re.sub(r'(ΣF|ΣJ|J|F|I|T)(압축|복원|평균|최종|결합|계|외)', r'\1<sub>\2</sub>', parts[i])
    (SITE / 'lecture15.html').write_text(''.join(parts), encoding='utf-8')


if __name__ == '__main__':
    build()
