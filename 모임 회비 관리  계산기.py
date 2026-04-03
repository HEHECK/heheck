import gradio as gr

# 계산 함수
def calculate(total_amount, people, tip_percent):
    # 입력값 예외 처리
    if people <= 0:
        return 0, 0

    # 1. 팁 포함 전체 금액 계산 (소수점 버림)
    total_with_tip = int(total_amount * (1 + tip_percent / 100))

    # 2. 1인당 금액 계산
    per_person = total_with_tip / people

    # 100원 단위 반올림
    per_person_rounded = int(round(per_person / 100) * 100)

    return per_person_rounded, total_with_tip


# Gradio 인터페이스 구성
with gr.Blocks() as app:
    gr.Markdown("## 모임 회비 관리 계산기")

    # 입력 컴포넌트
    total_input = gr.Number(label="총 금액 (원)", value=0)
    people_input = gr.Number(label="인원 수 (명)", value=1, precision=0)
    tip_slider = gr.Slider(0, 20, step=1, label="팁/서비스 비율 (%)", value=0)

    # 출력 컴포넌트
    per_person_output = gr.Number(label="1인당 금액 (원)")
    total_output = gr.Number(label="팁 포함 총 금액 (원)")

    # 버튼
    btn = gr.Button("계산하기")

    # 버튼 클릭 시 함수 실행
    btn.click(
        fn=calculate,
        inputs=[total_input, people_input, tip_slider],
        outputs=[per_person_output, total_output]
    )

# 실행
app.launch()