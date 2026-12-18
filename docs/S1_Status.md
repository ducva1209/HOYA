# Session 1 — Trạng thái (snapshot 2026-12-17)

> **Bản v2 của Session 1 (15 Part, HPG1):** [`S1_Additive_SiO2_FP_Slurry_v2.md`](S1_Additive_SiO2_FP_Slurry_v2.md) (2026-12-18).
> **Sản phẩm cuối:** [`S1_Final_HPG1_Additive_Report.md`](S1_Final_HPG1_Additive_Report.md) + `templates/S1_HPG1_Data_Templates.xlsx`. Item mục tiêu: **HPG1**. File này chỉ giữ để truy vết.

> Tóm tắt trạng thái của `S1_Additive_SiO2_FP_Slurry.md` (v1), dựa trên `01_RS-F_Data_Review.md` và `02_RS-F_ExDO_FPSR_Report_Review.md`.
> Phạm vi: chỉ hệ SiO2. Polishing program **khóa** trong Session 1. Không có số liệu mới trong file này.
> Nhãn: **[CF]** CONFIRMED FINDING · **[SH]** SCIENTIFICALLY SUPPORTED HYPOTHESIS · **[EV]** EXPERIMENTAL VALIDATION REQUIRED.
> Quy đổi nhãn cũ trong 01/02: [D]/[K] → [CF]; [L]/[H] → [SH]; [E] → [EV].

## 1. Bối cảnh đã xác lập
- Slurry RS-F: SIH-18PH (hoặc DGS-G0901), pha 19%; citric acid 0.65% + Na3PO4 0.65%; Na2SO4; pH 2/3/4 chỉnh bằng H2SO4 5%; lọc 1 µm → 0.1 µm; slurry life 30 batch (H10: 40); hủy sau 2 ngày **[CF – 01]**.
- PC2506C 0.5% đang dùng cho H10-N105Z ở pH 4 **[CF – 01]**.
- **HPG1 hiện đang dùng PC2508C-X3** (15 mL/tank 9 kg, pH 2; D20, người dùng xác nhận 2026-12-17) **[CF]**. Mọi test additive cho HPG1 phải dùng REF có PC2508C-X3. Quan hệ giữa PC2508C-X3 và PC2506C chưa rõ.
- Thời gian polishing tăng theo slurry life ⇒ RR hiệu dụng giảm (ước tính thô ≈ 30%, H10 VA) **[CF – 01]**.
- ExDO ổn định đến slurry #20 rồi giảm nhanh; refresh @#15 làm SR +3.9–5.5% **[CF – 02, 1 MC]**.
- Cơ chế Ba/Ca/Mg leach → BaSO4 → pad clogging: **[SH]**, chưa có ICP hay SEM/EDX.
- Mục tiêu additive: **duy trì PR/SR theo slurry life**. Giảm sedimentation là mục tiêu thứ yếu.

## 2. Shortlist
| Rank | Additive | Trạng thái | Gate |
|---|---|---|---|
| 1 | Sulfonated anionic polymer (NSF, PSS, AA/AMPS, PVS) | [SH] – L1 (A, patent), L17 (D) | Mẫu từ supplier; FTO US 9,053,736 |
| 2 | Citric acid optimization | Đang dùng [CF]; hiệu quả tối ưu [EV] | Kết quả đánh giá citric mới |
| 3 | PC2506C (N105Z) / **PC2508C-X3 (HPG1, đang dùng)** | Đang dùng [CF]; cơ chế chưa rõ | TDS cả hai; kết quả test "GD7S + PC2508C-X3" (D20) |
| 4 | SHMP | [SH]; thủy phân ở pH thấp | ICP xác nhận ion đa hóa trị; đo ortho-P |
| 5 | Nonionic polymer Mw thấp (PEG/PVP/HEC) | [SH]; rủi ro bridging | Chỉ khi ưu tiên defect; filterability 0.1 µm |

Actos: chờ TDS. Loại: H2O2, ascorbic/erythorbic, KOH, IPA, CEOLUS RC-591, fluorosilicic acid, EDTA (pH 2–3).
Không có nồng độ nào được đề xuất. Dose lấy theo D_sat, tỷ lệ mol với ion đo bằng ICP, hoặc theo mức production hiện tại.

## 3. Top 5 actions
1. Thu TDS/SDS/CoA: SIH-18PH, DGS-G0901, PC2506C, Actos, EFFECT G-AD18-HY. Lấy kết quả đánh giá citric acid mới.
2. Slurry aging trên production (#1, 5, 10, 15, 20, 25, 30): ICP Ba/Ca/Mg/Al/Na/Si, SO4²⁻, pH, conductivity, PSD + LPC, filterability, ghép với PR/SR/ExDO.
3. Đọc `15. SEM&EDX.xlsx`; SEM/EDX pad đầu/cuối slurry life (HPG1 vs GD7S).
4. Mẫu polymer sulfonate kèm TDS/Mw; FTO patent L1 với bộ phận IP.
5. MSA cho phép đo slurry; quy trình lấy/lưu used slurry (M2); SOP mixing sequence lab.

## 4. Thông tin còn thiếu
| Ưu tiên | Thông tin |
|---|---|
| P1 | TDS/SDS: SIH-18PH, DGS-G0901, PC2506C, **PC2508C-X3 (có trong HPG1 Ref D20, 15 mL/9 kg)**, Actos, EFFECT G-AD18-HY; lý do và dữ liệu áp dụng PC2506C cho N105Z |
| P1 | ICP ion + SEM/EDX theo slurry life (đầu vào Phase 1; quyết định giả thuyết BaSO4) |
| P1 | Kết quả đánh giá citric acid mới (Judgment 7–12 Sep, 10–12 Aug) |
| P1 | Công thức pha chính xác theo item và SOP mixing; nghĩa "19%" (% slurry gốc hay % solid) |
| P2 | Thành phần glass HPG1/GD7S (Ba, Ca, Mg, Al, B, Zn…) |
| P2 | Thiết bị lab có sẵn (DLS, LPC, zeta, viscometer, turbidimeter, ICP, centrifuge) |
| P2 | Giới hạn xả thải P/COD, quy trình EHS |
| P2 | Margin non-inferiority (PR, defect, ExDO) do PE manager chốt; số MC cấp cho test |
| P2 | Program khóa cho Session 1: Ref hay Cond 4 (phụ thuộc quyết định Session 2/Master) |

## 5. Điểm cần chỉnh trong `S1_Additive_SiO2_FP_Slurry.md`
- Dòng kết "READY TO START SESSION 2": Session 2 là session riêng, nên Session 1 chỉ cần ghi "Session 1 v1 completed".
- Tham chiếu L20: khoảng PVP 0.005–0.8 wt% đến từ một patent khác, chưa xác định số patent ⇒ không dùng làm cận cho tới khi xác minh.
- L4, L8, L10, L13, L14, L15: thiếu tác giả hoặc DOI ⇒ giữ ở mức "chưa xác minh đầy đủ".
