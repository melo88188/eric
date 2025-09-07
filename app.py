import streamlit as st
from caprini_vte import compute_caprini_score

st.title("Caprini VTE 风险评分工具")

st.write("根据外科患者 Caprini 评分表，计算 VTE 风险分层。")

# 输入表单
with st.form("caprini_form"):
    st.subheader("基本信息")
    age_41_60 = st.checkbox("年龄 41-60 岁")
    age_61_74 = st.checkbox("年龄 61-74 岁")
    age_ge75 = st.checkbox("年龄 ≥75 岁")

    bmi_gt_25 = st.checkbox("BMI > 25kg/m²")

    minor_surgery = st.checkbox("小手术")
    major_surgery_gt45m = st.checkbox("大手术 >45min")
    laparoscopic_gt45m = st.checkbox("腹腔镜手术 >45min")
    arthroscopy = st.checkbox("关节镜手术")

    vte_history = st.checkbox("VTE 史")
    vte_family_history = st.checkbox("VTE 家族史")

    stroke_lt1m = st.checkbox("脑卒中 <1月")
    elective_joint_replacement = st.checkbox("择期关节置换术")
    hip_pelvis_leg_fracture = st.checkbox("髋/骨盆/下肢骨折")
    spinal_cord_injury_lt1m = st.checkbox("急性脊髓损伤 <1月")

    malignancy = st.checkbox("恶性肿瘤")
    bedridden = st.checkbox("卧床患者")
    bedridden_gt72h = st.checkbox("卧床 >72h")
    plaster_immobilization = st.checkbox("石膏固定")
    central_venous_access = st.checkbox("中心静脉通路")

    varicose_veins = st.checkbox("静脉曲张")
    pregnancy_postpartum = st.checkbox("孕妇或产后")
    miscarriage_history = st.checkbox("不明原因或习惯性流产史")
    hormone_therapy = st.checkbox("口服避孕药/激素替代治疗")

    intoxication_lt1m = st.checkbox("严重中毒 <1月")
    severe_lung_disease_lt1m = st.checkbox("严重肺病 <1月")
    lung_function_abnormal = st.checkbox("肺功能异常")
    acute_mi = st.checkbox("急性心肌梗死")
    chf_lt1m = st.checkbox("心衰 <1月")
    ibd_history = st.checkbox("炎性肠病史")

    factor_v_leiden = st.checkbox("凝血因子 V Leiden 突变")
    prothrombin_g20210a = st.checkbox("凝血酶原 G20210A 突变")
    lupus_anticoagulant = st.checkbox("狼疮抗凝物阳性")
    hyperhomocysteine = st.checkbox("同型半胱氨酸升高")
    hit = st.checkbox("肝素诱导的血小板减少症")
    other_thrombophilia = st.checkbox("其他血栓形成倾向")

    submitted = st.form_submit_button("计算得分")

if submitted:
    data = locals()
    result = compute_caprini_score(data)

    st.subheader("计算结果")
    st.write(f"**总分:** {result['total']}")
    st.write(f"**风险分层:** {result['risk']}")

    st.write("**详细得分:**")
    for label, pts in result["details"]:
        if pts > 0:
            st.write(f"- {label}: +{pts} 分")