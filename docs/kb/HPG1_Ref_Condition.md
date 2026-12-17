# HPG1 – Điều kiện chuẩn (Ref) RS-F/FP V1 Hamai

> Nguồn: Drive folder `1dBOiceLMrabQqmQv4tiBtmd6dBrjOlkI`, do người dùng chỉ định ngày 2026-12-17 là "điều kiện HPG1 chuẩn".
> Folder có 2 file:
> - **D20 `20250701 HPG1 condition (15,11).xlsx`**: sheet điều kiện đầy đủ (modified 2025-07-31).
> - **D21 `20250605 HPG1 condition.xlsx`**: chỉ có program Repolish P3, bảng P-time và bảng Test 1/2 (modified 2026-01-13).
>
> Dưới đây là trích xuất trung thực, không thêm số. Tài liệu gốc không bị chỉnh sửa.

## 1. Điều kiện chung (D20)
| Hạng mục | Giá trị |
|---|---|
| Máy / site | Hamai, V1 – HPG1 |
| Stock removal | Target 0.8 µm; LSL 0.3 µm |
| Sorting thickness diff | 0.7 µm |
| Weight / sub | 650 kg |
| Speed (Lower/Upper) | Header: **P7 = 15/8, P8 = 15/11** (xem cảnh báo §4) |
| Koten/Jiten (Revo/Rota) | 2/−3 rpm |
| Circulator stop | 10 s |
| Pad | SH02N (YT3); max 70 h; lỗ cấp slurry Ø6 × 24 holes |
| Slurry | SIH-18PH (40%), nồng độ 19.00%; 4.275 kg/lần; life 30 batch (9 L); refill H2SO4 5% 5 mL mỗi batch |
| Flow rate | 1.6 ± 0.3 L/min (24 lỗ cấp; máy có 2 & 4 lỗ thoát) |
| Na2SO4 10% | 0.50% |
| Buffer | Citric acid 0.65%; Na3PO4 0.65% |
| Additive | **PC2508C-X3**, thêm 15 mL/tank 9 kg |
| Use | 0.9 kg (tất cả Na2SO4 & buffer); nước bù đủ 9 kg |
| pH adjust | H2SO4 5% → **pH 2** |
| Carrier | Fixed double carrier.<br>Inner: EG H10 0.4T (etching hole + surface), life ≤ 3000 ± 50 batch, re-etch hole mỗi 1000 batch, etching surface 6.0 h / hole 3.0 h.<br>Outer: SUS H10 0.45T, life ≤ 4000 ± 50 batch |
| Cooling | IN → OUT; 2.5 L/min (Upper 1 / Lower 1.5) khi dressing và polishing; inlet joban & slurry tank: VB 17.0 °C |
| Plate temp | Full contact 22 °C; trước dressing 23.0 ± 0.5 °C; trước polishing slurry #1 23.5 ± 0.5 °C; sau polishing ≥ 22.0 °C |
| RO water temp | Cleaning 23.0 ± 0.5 °C; dressing & mixing 23.5 ± 0.5 °C |
| Dressing new pad | D#600 Irregular; 100 kg; RO 6–max L/min; life 30–400 min |
| Dressing normal pad | D#600 Blocky; 100 kg; RO 8–10 L/min.<br>Rule: 30–100 min → 2 min; 101–300 → 3; 301–600 → 4; 601–1200 → 7; 1201–1500 → 10; 1501–1800 → 12.<br>Life ≤ 1800 min |
| Filter mother tank | Step 1: XBC01A 1.0 µm + DSP02010E1 0.2 µm<br>Step 2 & 3: DSP01010E1 0.1 µm<br>Step 4 (mixing buffer): 0.2 µm + 0.1 µm |
| Filter tại máy | Inlet XBC01A 1 µm (1000 batch); outlet DSP01010E1 0.1 µm (4000 batch) |
| Filter additive | PSP4010V1 0.04 µm, 3 ngày |
| Filter RO | Inlet DSP02010E1 0.2 µm; outlet PP0401SV1 0.45 µm; 60 ngày (30 ngày nếu dùng chung cho mixing) |

## 2. Program (D20)
| Bước | M code | Time | Load kg | P7 Low/Up | P8 Low/Up |
|---|---|---|---|---|---|
| 01 | 08 | 0:10 | 100 | 0/0 (Revo/Rota 2/−3) | 0/0 |
| 02 | 10 | 0:01 | 100 | 0/0 | 0/0 |
| 03 | 03 | 0:10 | 100 | 15/8 | 15/8 |
| 04 | 00 | 0:10 | 650 | **15/11** | **15/8** |
| 05 | 50 | main | 650 | **15/11** | **15/8** |
| 06 | 32 | 2:00 | 650 | **15/11** | **15/8** |
| 07 | 09 | 0:10 | 170 | **15/11** | **15/8** |
| 08 | 11 | 0:04 | 100 | 8/10 | 8/10 |
| 09 | 05 | 0:03 | 100 | 0/0 | 0/0 |
| 10 | 55 | 0:01 | 100 | 0/0 | 0/0 |
| 11 | 30 | 0:00 | 100 | 0/0 | 0/0 |

- Thời gian M code 50 theo slurry life ("Time mài gốc", tất cả pad life; xem đính chính §5 và bảng hiện hành §6):
  - Slurry 1: 6.5 min; slurry 2–6: 6; slurry 7–11: 6.5; slurry 12–19: 7; slurry 20–24: 7.5; slurry 25–30: 8.
  - Trung bình 7.02 min.
- Bảng Test (trong cả D20 và D21):

  | | Test 1 | Test 2 |
  |---|---|---|
  | Program | giống GD7S | điều kiện V2, 15/8 |
  | P-time | 7.02 min | 7.02 min |
  | Cooling | flexible 5 L/min (2/3) | V2 2.5 L/min (1/1.5) |
  | Slurry | giống GD7S | giống GD7S + PC2508C-X3 |
  | Flow | 1.6 L/min | 1.6 L/min |
  | Pad life | 5–50 h | > 40 h |
  | Số máy | 4 | 4 |

## 3. Bổ sung từ D21
- Repolish P3:
  - Bước 04–05 (650 kg) và bước 06 (code 09, 170 kg): 15/11.
  - Bước 07 (code 11, 100 kg): 8/10.
  - Không có bước code 32 2:00.
- Bảng P-time "Mass HPG1" có 3 cột không có tiêu đề rõ (đọc được "Pad life ≤ 20h", "Pad life > 20h" và 1 cột thứ ba). Trung bình 6.95 / 6.47 / 5.5 min.
- Bảng P-time theo loại -P/-P1/-PR, PO (= -P/-P1 + 1 min) và -PK/-PK1. Trung bình 3.45 / 3.95 / 4.45 / 5.5 min.
  - Việc gán cột ↔ loại chưa rõ trong text trích xuất, cần người dùng xác nhận.

## 4. Xác nhận của người dùng (2026-12-17)
- **Speed Ref HPG1 theo pad life:** pad life < 40 h → **15/11**; pad life > 40 h → **15/8** (Lower/Upper).
  - Theo bảng program trong D20: P7 = 15/11 và P8 = 15/8. Nhãn ở header D20 có vẻ bị đảo; ghi nhận, không sửa file gốc.
  - Khớp với action đã áp dụng trong W15 (D09): 15/11 6 min cho pad life 0–40 h, 15/8 6.5 min cho > 40 h.
  - Ranh giới đúng 40 h chưa được nêu (W15 ghi 0–40 h / > 40 h).

## 5. Điểm còn chờ người dùng xác nhận
1. ~~**Speed P7/P8 mâu thuẫn trong D20.**~~ (đã xác nhận ở §4)
   - Header ghi P7 = 15/8, P8 = 15/11.
   - Bảng program lại ghi P7 main = 15/11, P8 main = 15/8.
   - Tên file là "(15,11)". Ref chuẩn hiện tại là P7 hay P8, và 15/11 hay 15/8?
2. **Additive:** file này ghi **PC2508C-X3**, còn `docs/01_RS-F_Data_Review.md` ghi **PC2506C 0.5% (N105Z)**. Hai mã này có phải hai chất khác nhau không?
3. **pH:** file này chỉnh về **pH 2**, còn dữ liệu RS-F trước đó ghi pH 2–4. Giải pháp dùng cho HPG1 là pH 2?
4. **Liên quan câu hỏi Ref của Session 01:** file chuẩn ghi 650 kg main / 170 kg sub, Revo/Rota 2/−3. Điều này khớp với nhóm "file 13.Aug.2026 (650/170 kg)", không khớp với deck v20 (550 kg). Deck v20 nên được xem là điều kiện test, không phải Ref?
- ~~"Time mài gốc" = thời gian toàn bộ program~~ (ghi nhầm, commit 028f083). **Đính chính (người dùng xác nhận 2026-12-17): "Time mài gốc" = CHỈ thời gian main step M code 50.** Tổng program = code 50 + các step cố định (2:49 theo D20).

## 6. Program & time table HPG1 hiện tại (ảnh người dùng gửi 2026-12-17) – Ref hiện hành
- Nguồn: ảnh chụp bảng program + "Mass HPG1" do người dùng gửi; ưu tiên hơn D20 khi khác nhau. Không sửa D20/D21 gốc.
- Program:
  - P1/P2: step 03–07 = 15/11 (khác D20: step 03 ở D20 là 15/8); step 08 = 100 kg 8/10.
  - P3: step 03–07 = 15/8; step 08 = 8/10.
  - Chung: 01 0:10 100 kg Revo/Rota 2/−3; 04 code 00 0:10 650 kg; 05 code 50 650 kg (thời gian theo bảng); 06 code 32 2:00 650 kg; 07 code 09 0:10 170 kg; 08 code 11 0:04 100 kg.
- Bảng thời gian code 50 (min) theo pad life × slurry life:

  | Slurry | ≤20 h | 20–40 h | >40 h |
  |---|---|---|---|
  | 1 | 4.5 | 4.5 | 4.5 |
  | 2–6 | 6 | 5.5 | 6.5 |
  | 7–11 | 6.5 | 6 | 7 |
  | 12–19 | 7 | 6.5 | 7.5 |
  | 20–24 | 7.5 | 7 | 8 |
  | 25–30 | 8 | 7.5 | 8.5 |
  | Trung bình | 6.95 | 6.47 | 7.43 |

- Khác D20 (một bảng chung 6.5/6/6.5/7/7.5/8, TB 7.02) và khác cột thứ ba của D21 (TB 5.5). Chưa rõ thời điểm chuyển từ D20 sang bảng này.
- Mốc 3.5 / 4.5 / 5.5 min trong `docs/02` §3.4 = **thời gian code 50** (người dùng xác nhận 2026-12-17).

## 7. Xác nhận bổ sung (người dùng, 2026-12-17)
- 2PL-246/254/255/256 hiện chạy program **Ref** (không còn P3 của Phase 3).
- Ref hiện hành ở **slurry #1** trên 4 MC này: **600 kg, code 50 −0.5 min** so với bảng §6. Khác D20 (650 kg).
- Chưa có: ngày chuyển P3 → Ref của từng MC.
