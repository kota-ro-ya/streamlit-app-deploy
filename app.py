import streamlit as st
st.title("サンプルアプリ②: 少し複雑なWebアプリ")

st.write("#### 動作モード1: 文字数カウント")
st.write("入力フォームにテキストを入力し、「実行」ボタンを押すことで文字数をカウントできます。")
st.write("#### 動作モード2: BMI計算")
st.write("身長と体重を入力することで、肥満度を表す体型指数のBMI値を算出できます。")

selected_item = st.radio("動作モードを選択してください。",["文字数カウント","BMI計算"])

st.divider()

if selected_item == "文字数カウント":
    input_message = st.text_area("文字数のカウント対象となるテキストを入力してください。")
    text_count = len(input_message)

else:
    height = st.number_input("身長(cm)を入力してください。",min_value=0)
    weight = st.number_input("体重(kg)を入力してください。",min_value=0)

if st.button("実行"):
    st.divider()

    if selected_item == "文字数カウント":
        if input_message:
            st.write(f"文字数: **{text_count}** です。")

        else:
            st.write("テキストが入力されていません。")
    else:
        if height and weight:
            try:
                bmi = round(int(weight)/((int(height)/100)**2),1)
                st.write(f"BMI値: **{bmi}** です。")
            
            except ValueError as e:
                st.error("身長と体重には0より大きい数値を入力してください。")
        
        else:
            st.error("身長または体重が入力されていません。") 