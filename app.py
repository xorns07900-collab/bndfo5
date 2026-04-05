import streamlit as st

def calculate():
    st.set_page_config(page_title="모임 회비 관리 계산기", layout="wide")
    
    st.title("모임 회비 관리 계산기")
    st.caption("총 금액, 인원 수, 팁 비율을 입력하여 1인당 부담할 금액을 계산합니다.")

    # 화면을 두 구역으로 나눔
    col1, col2 = st.columns(2)

    with col1:
        total_bill = st.number_input("총 금액 (원)", min_value=0, value=100000, step=1000)
        num_people = st.number_input("인원 수 (명)", min_value=1, value=4)
        tip_percent = st.slider("팁/서비스 비율 (%)", 0, 20, 10)
        
        col_btn1, col_btn2 = st.columns(2)
        with col_btn2:
            submit_btn = st.button("Submit", type="primary", use_container_width=True)
        with col_btn1:
            clear_btn = st.button("Clear", use_container_width=True)

    # 계산 로직
    total_with_tip = total_bill * (1 + tip_percent / 100)
    per_person = total_with_tip / num_people

    with col2:
        st.info("계산 결과")
        st.metric(label="1인당 금액 (원)", value=f"{int(per_person):,}원")
        st.metric(label="팁 포함 총 금액 (원)", value=f"{int(total_with_tip):,}원")

    if submit_btn:
        st.success("계산이 완료되었습니다!")
    
    if clear_btn:
        st.rerun()

if __name__ == "__main__":
    calculate()