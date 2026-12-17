import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.comments import Comment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

OUT=sys.argv[1]
F="Arial"
HDR=PatternFill("solid",fgColor="1F4E78"); HF=Font(name=F,bold=True,color="FFFFFF",size=10)
INP=PatternFill("solid",fgColor="FFF2CC"); CALC=PatternFill("solid",fgColor="E2EFDA"); EX=PatternFill("solid",fgColor="EDEDED")
thin=Side(style="thin",color="BFBFBF"); B=Border(left=thin,right=thin,top=thin,bottom=thin)
NF=Font(name=F,size=10); BLUE=Font(name=F,size=10,color="0000FF"); EXF=Font(name=F,size=10,italic=True,color="7F7F7F")
N=200  # data rows

wb=Workbook()
def title(ws,t,sub):
    ws["A1"]=t; ws["A1"].font=Font(name=F,bold=True,size=13,color="1F4E78")
    ws["A2"]=sub; ws["A2"].font=Font(name=F,italic=True,size=9,color="595959")
def table(ws,cols,example,formulas,row0=4,widths=None,validations=None):
    for j,(h,note) in enumerate(cols,1):
        c=ws.cell(row=row0,column=j,value=h); c.font=HF; c.fill=HDR; c.border=B
        c.alignment=Alignment(wrap_text=True,vertical="center",horizontal="center")
        if note: c.comment=Comment(note,"S02")
        ws.column_dimensions[get_column_letter(j)].width=(widths or {}).get(j,14)
    ws.row_dimensions[row0].height=45
    for r in range(row0+1,row0+1+N):
        ex=(r==row0+1)
        for j,(h,_) in enumerate(cols,1):
            c=ws.cell(row=r,column=j); c.border=B
            if j in formulas:
                c.value=formulas[j](r); c.fill=CALC; c.font=EXF if ex else NF
                fmt=formulas.get(('fmt',j)) if False else None
            else:
                if ex: c.value=example.get(j)
                c.fill=EX if ex else INP; c.font=EXF if ex else BLUE
    ws.freeze_panes=ws.cell(row=row0+1,column=3)
    for v in (validations or []):
        ws.add_data_validation(v)

# ---------- README ----------
ws=wb.active; ws.title="README"
title(ws,"HPG1 Additive / Slurry study — Data templates (Session 1 / S02)","Phiên bản 1 · 2026-12-17 · Item HPG1 · Ref D20 + bảng code 50 hiện hành · Program KHÓA trong mọi test")
rows=[
("Mục đích","Template ghi dữ liệu cho R1 (slurry aging HPG1), R2 (ultrasonic lab), R6 (slurry swap @#20) và dữ liệu batch để tính PR theo slurry life. Phương pháp chi tiết: docs/S1_Final_HPG1_Additive_Report.md."),
("Ô cần điền","Nền VÀNG, chữ xanh = ô nhập liệu."),
("Ô tự tính","Nền XANH LÁ = công thức, KHÔNG sửa."),
("Dòng ví dụ","Dòng đầu tiên (nền XÁM, chữ nghiêng, ID bắt đầu 'EX-') chỉ minh họa định dạng. KHÔNG phải dữ liệu đo. Xóa hoặc giữ nguyên, không đưa vào phân tích."),
("Đơn vị","Ghi đúng đơn vị trong tiêu đề cột. Không đổi đơn vị trong cột."),
("Không có dữ liệu","Để trống. Không điền 0 thay cho 'không đo'."),
("Bảo mật","Không ghi mã nhân viên hay dữ liệu cấp slip vào file nếu file được đưa lên repo public. File raw production (Sum_HPG1_*.xlsm) không lưu trong repo."),
("Sheet R1_Sampling","Một dòng = một mẫu slurry (một MC × một slurry life # × một lần lấy). Gồm đo tại chỗ, PSD/LPC, dịch lọc (ICP, IC, silica hòa tan) và cặn trên màng."),
("Sheet R1_Decision","Tiêu chí BaSO4 và aggregation cho từng mẫu. Cột kết luận tự tính từ các cờ Y/N."),
("Sheet R2_Lab","Ultrasonic lab, 4 arm: A0 Ref / A1 US + làm mát / A2 US không làm mát / A3 gia nhiệt không US. Lượng nước bù và % solid tự tính."),
("Sheet R6_Swap","Slurry swap tại #20 (A: tiếp tục slurry cũ; B: slurry mới, đếm lại từ #1 – D1-a). Một dòng = một disk; ExDO trung bình 2 side, cờ NG theo side và theo disk, PR tự tính. Biến ghi theo yêu cầu S01."),
("Sheet Batch_PR","Dữ liệu batch để tính PR = SR / thời gian code 50, kèm tier pad life và bin slurry life tự tính."),
("Sheet Ref_PR_bins","Bảng code 50 Ref hiện hành và P.rate chuẩn hóa (1 MC) có nguồn. Tỷ số thực tế / cần tự tính (Report §5.2)."),
("Spec ExDO","LL −15 nm, UL 40 nm (data sheet Microxam, docs/02 §2.2). Sửa ở sheet Ref_PR_bins nếu spec đổi."),
("Tier pad life","≤20 h / 20–40 h / >40 h, theo bảng code 50 Ref. Ranh giới đúng 20 h và 40 h CHƯA được xác nhận (công thức xếp 20 h vào ≤20 h, 40 h vào 20–40 h)."),
]
for i,(k,v) in enumerate(rows,4):
    ws.cell(row=i,column=1,value=k).font=Font(name=F,bold=True,size=10)
    c=ws.cell(row=i,column=2,value=v); c.font=NF; c.alignment=Alignment(wrap_text=True,vertical="top")
ws["A5"].fill=INP; ws["A6"].fill=CALC; ws["A7"].fill=EX
ws.column_dimensions["A"].width=22; ws.column_dimensions["B"].width=110

# ---------- Ref_PR_bins ----------
ws=wb.create_sheet("Ref_PR_bins")
title(ws,"Ref HPG1 — code 50 time & measured P.rate by slurry life","Nguồn: bảng code 50 Ref hiện hành (ảnh người dùng gửi, qua Master 2026-12-17); P.rate: Sum_HPG1_V7.xlsm sheet P.rate, nhóm Ref, 1 MC 2PL-254, 2026-07-01→11-13, chuẩn hóa về bin 2–6 (Master). [CF – 1 MC, chưa kiểm định]")
bins=["Slurry 1","2–6","7–11","12–19","20–24","25–30"]
tiers=["≤20 h","20–40 h",">40 h"]
t50={"≤20 h":[4.5,6,6.5,7,7.5,8],"20–40 h":[4.5,5.5,6,6.5,7,7.5],">40 h":[4.5,6.5,7,7.5,8,8.5]}
pr={"≤20 h":[1.15,1,0.88,0.83,0.78,0.74],"20–40 h":[1.17,1,0.90,0.82,0.80,0.71],">40 h":[1.22,1,0.93,0.87,0.83,0.74]}
def blk(r0,lab,data,fmt,font,fill):
    ws.cell(row=r0,column=1,value=lab).font=Font(name=F,bold=True,size=10)
    for j,b in enumerate(bins,2):
        c=ws.cell(row=r0,column=j,value=b); c.font=HF; c.fill=HDR; c.border=B; c.alignment=Alignment(horizontal="center")
    for i,tname in enumerate(tiers,1):
        ws.cell(row=r0+i,column=1,value=tname).font=NF
        for j in range(6):
            v=data(tname,j,r0+i,j+2)
            c=ws.cell(row=r0+i,column=j+2,value=v); c.number_format=fmt; c.font=font; c.fill=fill; c.border=B
blk(4,"Code 50 time (min) — Ref",lambda t,j,r,c:t50[t][j],"0.0",BLUE,INP)
blk(9,"P.rate measured, normalized to bin 2–6 (1 MC)",lambda t,j,r,c:pr[t][j],"0.00",BLUE,INP)
L=get_column_letter
blk(14,"PR_rel required to keep SR = bin 2–6  (= t50(2–6)/t50(bin))",lambda t,j,r,c:f"=IFERROR($C{r-10}/{L(c)}{r-10},\"\")","0.00",NF,CALC)
blk(19,"Measured / required  (<1 = under-compensated)",lambda t,j,r,c:f"=IFERROR({L(c)}{r-10}/{L(c)}{r-5},\"\")","0.00",NF,CALC)
blk(24,"Total code 50 per slurry life (min)  — weights = batches per bin",lambda t,j,r,c:f"={L(c)}{r-20}*{L(c)}$29","0.0",NF,CALC)
ws.cell(row=29,column=1,value="Batches per bin").font=Font(name=F,bold=True,size=10)
for j,n in enumerate([1,5,5,8,5,6],2):
    c=ws.cell(row=29,column=j,value=n); c.font=BLUE; c.fill=INP; c.border=B
ws.cell(row=29,column=8,value="=SUM(B29:G29)").font=NF
ws.cell(row=29,column=9,value="← phải = 30 (slurry life 30 B, D20)").font=EXF
ws.cell(row=24,column=8,value="Total / life").font=HF; ws.cell(row=24,column=8).fill=HDR
for i in range(1,4):
    c=ws.cell(row=24+i,column=8,value=f"=SUM(B{24+i}:G{24+i})"); c.number_format="0.0"; c.fill=CALC; c.font=NF; c.border=B
ws.cell(row=31,column=1,value="ExDO spec LL (nm)").font=Font(name=F,bold=True,size=10)
c=ws.cell(row=31,column=2,value=-15); c.font=BLUE; c.fill=INP
ws.cell(row=32,column=1,value="ExDO spec UL (nm)").font=Font(name=F,bold=True,size=10)
c=ws.cell(row=32,column=2,value=40); c.font=BLUE; c.fill=INP
ws.cell(row=31,column=3,value="Nguồn: data sheet Microxam (docs/02 §2.2)").font=EXF
ws.cell(row=34,column=1,value="Giới hạn: 1 MC; độ phân giải SR 0.1 µm; chưa có khoảng tin cậy. Cập nhật bằng sheet Batch_PR khi có ≥ 2 MC.").font=EXF
ws.column_dimensions["A"].width=58
for j in range(2,10): ws.column_dimensions[L(j)].width=11

# ---------- R1_Sampling ----------
ws=wb.create_sheet("R1_Sampling")
title(ws,"R1 — Slurry aging sampling (HPG1, Ref)","Report §6.1. Lấy mẫu ngay sau batch, trước refill H2SO4; vị trí cố định (ưu tiên trước filter outlet). Đối chứng: C0 slurry tươi #0, C1 nền không silica, C2 màng trắng, C4 cặn filter máy, C5 pad.")
cols=[("Sample_ID",None),("Type","SAMPLE / C0 / C1 / C2 / C4 / C5"),("Date",None),("Time_sampled","hh:mm"),("MC",None),("Pad_ID",None),
("Pad_life_h",None),("Pad_tier","Tự tính từ Pad_life_h"),("Slurry_life_#","0 = slurry tươi (C0)"),("Sampling_point","vd: tank return (trước filter)"),
("Temp_C",None),("pH",None),("Cond_mS_cm",None),("Solid_pct","% khối lượng, sấy"),
("D10_nm",None),("D50_nm",None),("D90_nm",None),("LPC_gt0p5_per_mL","LPC > 0.5 µm"),("LPC_gt1_per_mL","LPC > 1 µm"),("Turbidity_NTU",None),
("Time_to_PSD_min","Thời gian từ lấy mẫu đến đo PSD"),
("Ba_mg_L","Dịch lọc, ICP"),("Ca_mg_L",None),("Mg_mg_L",None),("Al_mg_L",None),("Na_mg_L",None),("K_mg_L",None),("Si_mg_L","Si tổng hòa tan (ICP)"),
("SO4_mg_L","IC"),("Dissolved_silica_mg_L","Molybdate-reactive"),
("Vf_filtered_mL","Thể tích lọc qua màng 0.1 µm"),("Cake_mass_mg","Sau rửa DI và sấy"),("Cake_mg_per_L","Tự tính"),
("Ba_S_colocated_YN","EDX mapping, sau rửa"),("Morphology","crystal / sphere-cluster / angular-debris / mixed"),("EDX_fields_n","Số trường nhìn"),
("Ba_per_S_atomic","EDX bán định lượng (tùy chọn)"),("Code50_min_batch",None),("SR_um_batch",None),("PR_um_min","Tự tính = SR/code 50"),("Notes",None)]
idx={h:i+1 for i,(h,_) in enumerate(cols)}
def ref(h,r): return f"{L(idx[h])}{r}"
form={idx["Pad_tier"]:lambda r:f'=IF({ref("Pad_life_h",r)}="","",IF({ref("Pad_life_h",r)}<=20,"≤20 h",IF({ref("Pad_life_h",r)}<=40,"20–40 h",">40 h")))',
      idx["Cake_mg_per_L"]:lambda r:f'=IF(OR({ref("Vf_filtered_mL",r)}="",{ref("Vf_filtered_mL",r)}=0),"",{ref("Cake_mass_mg",r)}/{ref("Vf_filtered_mL",r)}*1000)',
      idx["PR_um_min"]:lambda r:f'=IF(OR({ref("SR_um_batch",r)}="",{ref("Code50_min_batch",r)}="",{ref("Code50_min_batch",r)}=0),"",{ref("SR_um_batch",r)}/{ref("Code50_min_batch",r)})'}
ex={idx["Sample_ID"]:"EX-R1-001",idx["Type"]:"SAMPLE",idx["Date"]:"2027-01-05",idx["Time_sampled"]:"09:40",idx["MC"]:"MC-xxx",idx["Pad_ID"]:"PAD-xxx",
    idx["Pad_life_h"]:12,idx["Slurry_life_#"]:20,idx["Sampling_point"]:"tank return",idx["pH"]:2.0,idx["Vf_filtered_mL"]:50,idx["Ba_S_colocated_YN"]:"N",idx["Morphology"]:"sphere-cluster",idx["Notes"]:"VÍ DỤ ĐỊNH DẠNG – không phải dữ liệu đo"}
dv1=DataValidation(type="list",formula1='"SAMPLE,C0,C1,C2,C4,C5"',allow_blank=True); dv1.add(f"{L(idx['Type'])}5:{L(idx['Type'])}{4+N}")
dv2=DataValidation(type="list",formula1='"Y,N"',allow_blank=True); dv2.add(f"{L(idx['Ba_S_colocated_YN'])}5:{L(idx['Ba_S_colocated_YN'])}{4+N}")
dv3=DataValidation(type="list",formula1='"crystal,sphere-cluster,angular-debris,mixed"',allow_blank=True); dv3.add(f"{L(idx['Morphology'])}5:{L(idx['Morphology'])}{4+N}")
table(ws,cols,ex,form,validations=[dv1,dv2,dv3])
for r in range(5,5+N):
    ws.cell(row=r,column=idx["Cake_mg_per_L"]).number_format="0.0"; ws.cell(row=r,column=idx["PR_um_min"]).number_format="0.000"

# ---------- R1_Decision ----------
ws=wb.create_sheet("R1_Decision")
title(ws,"R1 — Decision criteria per sample (BaSO4 vs silica aggregation vs glass debris)","Report §6.1.4. BaSO4 xác nhận khi ≥3/4 cờ = Y, hoặc XRD barite = Y. Cờ 'tăng theo life' và 'SI≥0' điền sau khi phân tích cả chuỗi slurry life (PHREEQC cho SI).")
cols=[("Sample_ID","Khớp R1_Sampling"),("MC",None),("Slurry_life_#",None),
("C1_Ba_S_colocated_YN","EDX sau rửa DI"),("C2_Crystal_morphology_YN","SEM"),("C3_Ba_in_cake_increases_YN","So với C0 theo chuỗi life"),("C4_SI_BaSO4_ge0_YN","SI = log(IAP/Ksp) từ ICP+IC"),
("BaSO4_criteria_count","Tự tính"),("XRD_barite_YN","Trên cặn tích phân C4 (nếu có)"),
("Agg_SiO_dominant_YN","Cặn chủ yếu Si/O, cầu dính kết"),("Agg_LPC_increases_YN","LPC tăng theo life"),
("Debris_BaCaMgAl_noS_YN","Thành phần glass, không có S"),("Verdict","Tự tính"),("Notes",None)]
idx={h:i+1 for i,(h,_) in enumerate(cols)}
def rf(h,r): return f"{L(idx[h])}{r}"
form={idx["BaSO4_criteria_count"]:lambda r:f'=COUNTIF({rf("C1_Ba_S_colocated_YN",r)}:{rf("C4_SI_BaSO4_ge0_YN",r)},"Y")',
 idx["Verdict"]:lambda r:(f'=IF({rf("Sample_ID",r)}="","",IF(OR({rf("BaSO4_criteria_count",r)}>=3,{rf("XRD_barite_YN",r)}="Y"),'
   f'IF(AND({rf("Agg_SiO_dominant_YN",r)}="Y",{rf("Agg_LPC_increases_YN",r)}="Y"),"BaSO4 + aggregation","BaSO4 confirmed"),'
   f'IF(AND({rf("Agg_SiO_dominant_YN",r)}="Y",{rf("Agg_LPC_increases_YN",r)}="Y"),"Silica aggregation dominant",'
   f'IF({rf("Debris_BaCaMgAl_noS_YN",r)}="Y","Glass debris","Inconclusive"))))')}
ex={1:"EX-R1-001",2:"MC-xxx",3:20,4:"N",5:"N",6:"N",7:"N",9:"N",10:"Y",11:"Y",12:"N",14:"VÍ DỤ ĐỊNH DẠNG"}
dv=DataValidation(type="list",formula1='"Y,N"',allow_blank=True)
for h in ["C1_Ba_S_colocated_YN","C2_Crystal_morphology_YN","C3_Ba_in_cake_increases_YN","C4_SI_BaSO4_ge0_YN","XRD_barite_YN","Agg_SiO_dominant_YN","Agg_LPC_increases_YN","Debris_BaCaMgAl_noS_YN"]:
    dv.add(f"{L(idx[h])}5:{L(idx[h])}{4+N}")
table(ws,cols,ex,form,widths={13:26,14:24},validations=[dv])

# ---------- R2_Lab ----------
ws=wb.create_sheet("R2_Lab")
title(ws,"R2 — Ultrasonic lab (mức 6 theo D13; không đặt mức mới)","Report §6.2. Arm: A0 Ref / A1 US + làm mát (giữ T_ref) / A2 US không làm mát / A3 gia nhiệt không US theo T(t) của A2 / A4 (tùy chọn) US không bù nước. Bù nước theo khối lượng đến m0.")
cols=[("Run_ID",None),("Day",None),("Arm","A0/A1/A2/A3/A4"),("Matrix","M1 tươi / M2 used #20–30"),("Rep",None),("Time_min","Thời điểm đo"),
("US_setting","Ghi đúng như thiết bị (mức 6)"),("US_power_W","Từ spec thiết bị"),("US_freq_kHz",None),("Volume_L",None),("US_on_min","Thời gian bật tích lũy"),
("Energy_J_per_L","Tự tính = W×60×min/L"),("T_ref_C","Không tự đặt"),("T_meas_C",None),("dT_C","Tự tính"),
("m0_g","Khối lượng ban đầu"),("m_before_topup_g",None),("Water_added_g","Tự tính = m0 − m"),("Solid_pct",None),
("pH",None),("Cond_mS_cm",None),("D50_nm",None),("D90_nm",None),("LPC_gt0p5_per_mL",None),("LPC_gt1_per_mL",None),("Turbidity_NTU",None),("Viscosity_mPas",None),
("Filter_time_0p1um_s","Cùng thể tích"),("Fe_mg_L","ICP – kim loại đầu dò"),("Ni_mg_L",None),("Cr_mg_L",None),("Ti_mg_L",None),("Dissolved_silica_mg_L",None),("Notes",None)]
idx={h:i+1 for i,(h,_) in enumerate(cols)}
def rr(h,r): return f"{L(idx[h])}{r}"
form={idx["Energy_J_per_L"]:lambda r:f'=IF(OR({rr("US_power_W",r)}="",{rr("Volume_L",r)}="",{rr("Volume_L",r)}=0),"",{rr("US_power_W",r)}*60*{rr("US_on_min",r)}/{rr("Volume_L",r)})',
      idx["dT_C"]:lambda r:f'=IF(OR({rr("T_meas_C",r)}="",{rr("T_ref_C",r)}=""),"",{rr("T_meas_C",r)}-{rr("T_ref_C",r)})',
      idx["Water_added_g"]:lambda r:f'=IF(OR({rr("m0_g",r)}="",{rr("m_before_topup_g",r)}=""),"",{rr("m0_g",r)}-{rr("m_before_topup_g",r)})'}
ex={1:"EX-R2-001",2:1,3:"A1",4:"M2",5:1,6:0,7:"6",14:None,34:"VÍ DỤ ĐỊNH DẠNG – không phải dữ liệu đo"}
dva=DataValidation(type="list",formula1='"A0,A1,A2,A3,A4"',allow_blank=True); dva.add(f"C5:C{4+N}")
dvm=DataValidation(type="list",formula1='"M1,M2"',allow_blank=True); dvm.add(f"D5:D{4+N}")
table(ws,cols,ex,form,validations=[dva,dvm])
for r in range(5,5+N):
    ws.cell(row=r,column=idx["Energy_J_per_L"]).number_format="#,##0"; ws.cell(row=r,column=idx["dT_C"]).number_format="0.0"; ws.cell(row=r,column=idx["Water_added_g"]).number_format="0.0"

# ---------- R6_Swap ----------
ws=wb.create_sheet("R6_Swap")
title(ws,"R6 — Slurry swap at #20 (A: continue old slurry; B: fresh slurry per Ref, restart count at #1 = D1-a)","docs/S02_R6_Run_Sheet.md. Một dòng = một disk. Cùng MC, cùng pad < 50 h; crossover AB/BA; program KHÓA = Ref hiện hành của MC (slurry #1 600 kg/−0.5 min; #2–30 650 kg, bảng 3 tier; không +1.5 min). ≥ 2 disk/batch; ghi cả baseline #18–20. Cờ NG dùng spec ở Ref_PR_bins!B31:B32.")
cols=[("Row_ID",None),("Date",None),("Time","hh:mm"),("MC",None),("Pad_ID",None),("Pad_lot",None),("Pad_life_h","Giờ liên tục"),("Pad_tier","Tự tính"),
("Sequence","AB / BA"),("Period","1 / 2"),("Branch","A / B"),("Window_batch","−2..0 = baseline #18–20; 1–10 = sau điểm #20"),("Slurry_life_#","A: 21–30; B: 1–10 (D1-a)"),("Batch_#",None),
("Program_ID",None),("Code50_min","Thời gian code 50 thực"),("Weight_kg",None),("Speed_LowUp","15/11 hoặc 15/8"),("Last_dressing","Ngày/giờ hoặc dresser min"),
("Plate_T_before_C",None),("Plate_T_after_C",None),("Slurry_T_before_C",None),("Slurry_T_after_C",None),("Microxam_#",None),
("Disk_pos","IN / OUT"),("ExDO_A_nm","Side A"),("ExDO_B_nm","Side B"),("ExDO_mean_nm","Tự tính = trung bình 2 side"),
("DubOff_A_nm",None),("DubOff_B_nm",None),("NG_LSL_A","Tự tính"),("NG_LSL_B","Tự tính"),("NG_USL_A","Tự tính"),("NG_USL_B","Tự tính"),("NG_LSL_disk","Tự tính: 1 nếu side nào < LL"),
("FPSR_um","Stock removal"),("FPSR_resolution_um","Độ phân giải thiết bị (vd 0.1)"),("SR_um_batch",None),("PR_um_min","Tự tính = SR/code 50"),
("R1_sample_ID","Nếu có lấy mẫu"),("Excluded_YN","Theo quy tắc §5.5"),("Exclusion_reason",None),("Analysis_set","Tự tính: Baseline (#18–20) / Early (1–3) / Primary (4–10)"),("Notes",None)]
idx={h:i+1 for i,(h,_) in enumerate(cols)}
def r6(h,r): return f"{L(idx[h])}{r}"
LL="Ref_PR_bins!$B$31"; UL="Ref_PR_bins!$B$32"
def ng(side,cmp,lim): return lambda r:f'=IF({r6(side,r)}="","",IF({r6(side,r)}{cmp}{lim},1,0))'
form={idx["Pad_tier"]:lambda r:f'=IF({r6("Pad_life_h",r)}="","",IF({r6("Pad_life_h",r)}<=20,"≤20 h",IF({r6("Pad_life_h",r)}<=40,"20–40 h",">40 h")))',
      idx["ExDO_mean_nm"]:lambda r:f'=IF(AND({r6("ExDO_A_nm",r)}="",{r6("ExDO_B_nm",r)}=""),"",AVERAGE({r6("ExDO_A_nm",r)},{r6("ExDO_B_nm",r)}))',
      idx["NG_LSL_A"]:ng("ExDO_A_nm","<",LL), idx["NG_LSL_B"]:ng("ExDO_B_nm","<",LL),
      idx["NG_USL_A"]:ng("ExDO_A_nm",">",UL), idx["NG_USL_B"]:ng("ExDO_B_nm",">",UL),
      idx["NG_LSL_disk"]:lambda r:f'=IF(AND({r6("NG_LSL_A",r)}="",{r6("NG_LSL_B",r)}=""),"",MAX({r6("NG_LSL_A",r)},{r6("NG_LSL_B",r)}))',
      idx["PR_um_min"]:lambda r:f'=IF(OR({r6("SR_um_batch",r)}="",{r6("Code50_min",r)}="",{r6("Code50_min",r)}=0),"",{r6("SR_um_batch",r)}/{r6("Code50_min",r)})',
      idx["Analysis_set"]:lambda r:f'=IF({r6("Window_batch",r)}="","",IF({r6("Window_batch",r)}<=0,"Baseline",IF({r6("Window_batch",r)}<=3,"Early","Primary")))'}
ex={idx["Row_ID"]:"EX-R6-001",idx["Date"]:"2027-01-05",idx["MC"]:"MC-xxx",idx["Pad_ID"]:"PAD-xxx",idx["Pad_life_h"]:30,idx["Sequence"]:"AB",idx["Period"]:2,idx["Branch"]:"B",
    idx["Window_batch"]:1,idx["Slurry_life_#"]:1,idx["Speed_LowUp"]:"15/11",idx["Disk_pos"]:"OUT",idx["FPSR_resolution_um"]:0.1,idx["Excluded_YN"]:"N",idx["Notes"]:"VÍ DỤ ĐỊNH DẠNG – không phải dữ liệu đo"}
dvs=[]
for h,lst in [("Branch","A,B"),("Sequence","AB,BA"),("Period","1,2"),("Disk_pos","IN,OUT"),("Excluded_YN","Y,N")]:
    d=DataValidation(type="list",formula1=f'"{lst}"',allow_blank=True); d.add(f"{L(idx[h])}5:{L(idx[h])}{4+N}"); dvs.append(d)
table(ws,cols,ex,form,validations=dvs)
for r in range(5,5+N):
    ws.cell(row=r,column=idx["PR_um_min"]).number_format="0.000"; ws.cell(row=r,column=idx["ExDO_mean_nm"]).number_format="0.00"
s0=6+N
ws.cell(row=s0,column=1,value="Tóm tắt mô tả (không loại dòng Excluded = Y ở đây; phân tích chính: mixed model, Run Sheet §6)").font=Font(name=F,bold=True,size=10)
heads=["Branch","n disk (ExDO_mean)","Mean ExDO_mean (nm)","NG LSL rate (disk)","Mean PR (µm/min)"]
for j,h in enumerate(heads,1):
    c=ws.cell(row=s0+1,column=j,value=h); c.font=HF; c.fill=HDR; c.border=B
rng=lambda h:f"{L(idx[h])}$6:{L(idx[h])}${4+N}"
for i,bname in enumerate(["A","B"],2):
    r=s0+i
    ws.cell(row=r,column=1,value=bname).font=NF
    ws.cell(row=r,column=2,value=f'=COUNTIFS({rng("Branch")},A{r},{rng("ExDO_mean_nm")},"<>")')
    ws.cell(row=r,column=3,value=f'=IFERROR(AVERAGEIFS({rng("ExDO_mean_nm")},{rng("Branch")},A{r}),"")').number_format="0.00"
    ws.cell(row=r,column=4,value=f'=IFERROR(SUMIFS({rng("NG_LSL_disk")},{rng("Branch")},A{r})/B{r},"")').number_format="0.0%"
    ws.cell(row=r,column=5,value=f'=IFERROR(AVERAGEIFS({rng("PR_um_min")},{rng("Branch")},A{r}),"")').number_format="0.000"
    for j in range(2,6): ws.cell(row=r,column=j).fill=CALC; ws.cell(row=r,column=j).border=B; ws.cell(row=r,column=j).font=NF

# ---------- Batch_PR ----------
ws=wb.create_sheet("Batch_PR")
title(ws,"Batch data for PR vs slurry life (≥ 2 MC needed)","Report §5.3. PR = SR / code 50. Bin và tier tự tính. Không ghi worker ID / dữ liệu cấp slip nếu file đưa lên repo public.")
cols=[("Date",None),("MC",None),("Pad_ID",None),("Pad_life_h",None),("Pad_tier","Tự tính"),("Slurry_life_#",None),("Slurry_bin","Tự tính"),
("Weight_kg",None),("Speed_LowUp","15/11 hoặc 15/8"),("Code50_min",None),("Code32_min",None),("SR_um",None),("PR_um_min","Tự tính"),
("Plate_temp_C",None),("Slurry_temp_C",None),("Intervention","none / refresh / circulation / test…"),("ExDO_mean_nm","Nếu có, cùng batch"),("Notes",None)]
idx={h:i+1 for i,(h,_) in enumerate(cols)}
def bp(h,r): return f"{L(idx[h])}{r}"
form={idx["Pad_tier"]:lambda r:f'=IF({bp("Pad_life_h",r)}="","",IF({bp("Pad_life_h",r)}<=20,"≤20 h",IF({bp("Pad_life_h",r)}<=40,"20–40 h",">40 h")))',
 idx["Slurry_bin"]:lambda r:(f'=IF({bp("Slurry_life_#",r)}="","",IF({bp("Slurry_life_#",r)}<=1,"Slurry 1",IF({bp("Slurry_life_#",r)}<=6,"2–6",'
   f'IF({bp("Slurry_life_#",r)}<=11,"7–11",IF({bp("Slurry_life_#",r)}<=19,"12–19",IF({bp("Slurry_life_#",r)}<=24,"20–24","25–30"))))))'),
 idx["PR_um_min"]:lambda r:f'=IF(OR({bp("SR_um",r)}="",{bp("Code50_min",r)}="",{bp("Code50_min",r)}=0),"",{bp("SR_um",r)}/{bp("Code50_min",r)})'}
ex={1:"2027-01-05",2:"MC-xxx",3:"PAD-xxx",4:12,6:22,8:650,9:"15/11",10:7.5,16:"none",18:"VÍ DỤ ĐỊNH DẠNG – không phải dữ liệu đo"}
table(ws,cols,ex,form)
for r in range(5,5+N): ws.cell(row=r,column=idx["PR_um_min"]).number_format="0.000"

for w in wb.worksheets:
    w.sheet_view.zoomScale=90
wb.save(OUT)
print("saved",OUT)
