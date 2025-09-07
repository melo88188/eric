# caprini_vte.py

def compute_caprini_score(data: dict) -> dict:
    """
    计算 Caprini VTE 风险评分
    data: dict，每个键是风险因素布尔值（True/False）
    返回: 总分 + 风险分层 + 详情
    """

    details = []

    def add(label, pts, cond):
        details.append((label, pts if cond else 0))

    # 1 分项
    add("年龄 41-60 岁", 1, data.get("age_41_60"))
    add("小手术", 1, data.get("minor_surgery"))
    add("体质指数 >25", 1, data.get("bmi_gt_25"))
    add("下肢静脉曲张", 1, data.get("varicose_veins"))
    add("孕妇或产后", 1, data.get("pregnancy_postpartum"))
    add("有不明原因的或习惯性流产史", 1, data.get("miscarriage_history"))
    add("口服避孕药或激素替代治疗", 1, data.get("hormone_therapy"))
    add("严重中毒(<1月)", 1, data.get("intoxication_lt1m"))
    add("严重肺病(含肺炎,<1月)", 1, data.get("severe_lung_disease_lt1m"))
    add("肺功能异常", 1, data.get("lung_function_abnormal"))
    add("急性心肌梗死", 1, data.get("acute_mi"))
    add("充血性心力衰竭(<1月)", 1, data.get("chf_lt1m"))
    add("炎性肠病史", 1, data.get("ibd_history"))
    add("卧床患者", 1, data.get("bedridden"))

    # 2 分项
    add("年龄 61-74 岁", 2, data.get("age_61_74"))
    add("关节镜手术", 2, data.get("arthroscopy"))
    add("大手术(>45min)", 2, data.get("major_surgery_gt45m"))
    add("腹腔镜手术(>45min)", 2, data.get("laparoscopic_gt45m"))
    add("恶性肿瘤", 2, data.get("malignancy"))
    add("卧床 >72h", 2, data.get("bedridden_gt72h"))
    add("石膏固定", 2, data.get("plaster_immobilization"))
    add("中心静脉通路", 2, data.get("central_venous_access"))

    # 3 分项
    add("年龄 ≥75 岁", 3, data.get("age_ge75"))
    add("VTE 史", 3, data.get("vte_history"))
    add("VTE 家族史", 3, data.get("vte_family_history"))
    add("凝血因子 V Leiden 突变", 3, data.get("factor_v_leiden"))
    add("凝血酶原 G20210A 突变", 3, data.get("prothrombin_g20210a"))
    add("狼疮抗凝物阳性", 3, data.get("lupus_anticoagulant"))
    add("血清同型半胱氨酸升高", 3, data.get("hyperhomocysteine"))
    add("肝素诱导的血小板减少症", 3, data.get("hit"))
    add("其他先天/获得性血栓形成倾向", 3, data.get("other_thrombophilia"))

    # 5 分项
    add("脑卒中(<1月)", 5, data.get("stroke_lt1m"))
    add("择期关节置换术", 5, data.get("elective_joint_replacement"))
    add("髋、骨盆或下肢骨折", 5, data.get("hip_pelvis_leg_fracture"))
    add("急性脊髓损伤(<1月)", 5, data.get("spinal_cord_injury_lt1m"))

    total = sum([p for _, p in details])

    if total <= 2:
        risk = "VTE 低危"
    elif 3 <= total <= 4:
        risk = "VTE 中危"
    else:
        risk = "VTE 高危"

    return {"total": total, "risk": risk, "details": details}
