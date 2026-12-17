# SESSION 1 — RESEARCH & OPTIMIZATION OF ADDITIVES FOR SiO2-BASED FINAL POLISHING SLURRY

> HOGV – PE Polishing | Phiên bản 1 | Dec-2026
> Phạm vi: **chỉ hệ SiO2** (colloidal silica abrasive ↔ additive ↔ glass ↔ pad ↔ slurry chemistry). **Không dùng kết quả CeO2** để suy luận.
> Tài liệu này thay thế phần định hướng CeO2 trong `A_Additive_Slurry_FP.md` cho FP.

**Ký hiệu phân loại mọi nhận định**
| Ký hiệu | Ý nghĩa |
|---|---|
| **[CF]** | CONFIRMED FINDING: dữ liệu HOYA đã có, hoặc kiến thức hóa học đã thiết lập |
| **[SH]** | SCIENTIFICALLY SUPPORTED HYPOTHESIS: có tài liệu hỗ trợ nhưng chưa kiểm chứng ở HOYA FP |
| **[EV]** | EXPERIMENTAL VALIDATION REQUIRED: chưa có bằng chứng đủ, cần thí nghiệm |

Nguồn tài liệu được phân loại: **(A)** SiO2 abrasive + glass substrate · **(B)** colloidal silica dispersion · **(C)** semiconductor CMP · **(D)** hệ khác (scale inhibition, glass corrosion…).

---

## 0. Xác nhận phạm vi & Research Framework

### 0.1 Phạm vi hai session
| Session | Chủ đề | Input chính | Trạng thái |
|---|---|---|---|
| **1** | Additive cho SiO2-based FP slurry (RS-F) | Dữ liệu slurry RS-F (`01_RS-F_Data_Review.md`), báo cáo ExDO/slurry life (`02_…`), danh sách hóa chất HOYA | **Tài liệu này** |
| **2** | FP polishing program → edge quality & defect | Deck `RS-F New Polishing program v20` (Cond 1–4, sub step 450 kg, smooth end step), báo cáo ExDO/FPSR | Chưa bắt đầu |

**Ranh giới giữa hai session:** trong Session 1, polishing program được **khóa** (dùng một program cố định, ví dụ Ref hoặc Cond 4, nhưng không đổi trong suốt test additive). Session 2 không thay đổi slurry. Ràng buộc này để tránh confounding giữa hai nhóm thay đổi.

### 0.2 Framework Session 1 (theo 8 câu hỏi)
| Bước | Câu hỏi | Phần trong tài liệu |
|---|---|---|
| 1. Problem | Vấn đề slurry thực tế ở RS-F là gì? | §1, §2.1 |
| 2. Mechanism | Hóa học bề mặt silica/glass ở pH 2–4 hoạt động thế nào? | §5 |
| 3. Evidence | Tài liệu nào hỗ trợ? | §2 (Part 2), §15 |
| 4. Hypothesis | Additive nào, theo cơ chế nào? | §3, §4, §7 |
| 5. Experiment | Lab screening → machine test | §8, §10 |
| 6. Evaluation | Phân biệt dispersion thật với "settling giảm do viscosity" như thế nào? | §9 |
| 7. Optimization | Dose-response, desirability | §9.5, §10 |
| 8. Implementation | Mixing, filter, waste, EHS, cost | §11, §12 |

### 0.3 Framework Session 2 (để sẵn, không triển khai)
Problem (ExDO NG 21.5% và scratch Z-channel ở HLAO) → Mechanism (sub step 450 kg, smooth end step; FPSR) → Evidence (Cond 1–4, W37/4M) → Hypothesis (tách hiệu ứng A và B đang bị gộp) → Experiment (tách A/B, đánh giá Revo/Rota, polishing time) → Evaluation (mixed model theo MC/pad/slurry life) → Optimization (FPSR window × capacity) → Implementation (mở rộng 1 line).

---

# PART 1 — EXECUTIVE SUMMARY

1. **Hệ thực tế [CF – dữ liệu HOYA, 01]:**
   - Slurry RS-F: CATALOID SIH-18PH (hoặc DGS-G0901), solid ≈ 19%.
   - Buffer: citric acid 0.65% + Na3PO4 0.65%; Na2SO4.
   - pH 2/3/4, chỉnh bằng H2SO4; lọc 1 µm → 0.1 µm; slurry life 30 batch.
   - Additive PC2506C đã dùng cho H10-N105Z.
   - ⇒ Đây là **acidic colloidal silica** (gần IEP của silica), **không phải** hệ kiềm như phần lớn tài liệu CMP silica.

2. **Vấn đề slurry thật [CF – W37]:**
   - PR/SR giảm theo slurry life; ExDO giảm nhanh sau slurry #20.
   - Slurry refresh @#15 làm SR tăng 3.9–5.5%.
   - Giả thuyết của báo cáo: ion Ba/Ca/Mg leach từ glass HPG1 → kết tủa (BaSO4) / pad clogging **[SH]**.
   - ⇒ Mục tiêu additive số 1 là **duy trì tính chất slurry theo slurry life**. Giảm sedimentation đơn thuần là thứ yếu, vì colloidal silica tươi ở nồng độ này thường không lắng đáng kể trong 2 ngày **[EV]**.

3. **Ở pH 2–4, quy luật cơ chế khác với pH kiềm:**
   - Bề mặt silica gần trung hòa điện, nên ổn định điện tĩnh yếu **[CF – kiến thức chuẩn]**.
   - Silica vẫn bền ở vùng pH thấp nhờ cơ chế non-DLVO (hydration), kể cả ở nồng độ điện ly cao (Depasse & Watillon 1970) **[SH (B)]**.
   - Cation đa hóa trị (Ba²⁺, Ca²⁺, Mg²⁺) làm mất ổn định silica mạnh hơn Na⁺ (Metin 2011) **[SH (B)]**.
   - Polymer anion loại carboxylate (PAA, CMC) gần như **không ion hóa ở pH < 4.5**. Chúng hấp phụ lên silica bằng H-bond và có thể gây **bridging flocculation** thay vì ổn định **[SH (B)]**.

4. **Phát hiện quan trọng nhất từ literature:**
   - **Polymer có nhóm sulfonic acid** (−SO3H, strong acid, ion hóa hoàn toàn cả ở pH 2) là nhóm duy nhất có bằng chứng **trực tiếp cho silica + aluminosilicate glass substrate ở pH acid**. Patent US 9,053,736 B2: silica + polymer sulfonic acid (ví dụ β-naphthalenesulfonate formaldehyde condensate), Mw 3,000–100,000, giảm waviness **[SH (A, patent)]**.
   - Đồng thời, polymer sulfonate (polyvinyl sulfonate) là chất ức chế BaSO4 hiệu quả ở **pH < 4**, nơi phosphonate và polyacrylate kém hiệu quả (US 4,710,303) **[SH (D, patent)]**.
   - ⇒ **Ứng viên mới ưu tiên #1: polymer sulfonate.**

5. **Hóa chất HOYA:**
   - Citric acid (đang dùng, đang được đánh giá) → giữ làm **reference/buffer**, tối ưu dose.
   - SHMP → ứng viên có điều kiện: sequestrant Ca/Mg, nhưng bị thủy phân nhanh ở pH thấp **[SH]**.
   - Loại khỏi danh sách additive, có giải thích: H2O2, ascorbic/erythorbic acid, KOH, IPA, CEOLUS RC-591, fluorosilicic acid.
   - Không phải additive: SIH-18PH (abrasive), SHOROX A-10 / LUMINOX TE-98 (abrasive CeO2 của công đoạn khác), FO#1000, A#800.
   - Cần TDS: EFFECT G-AD18-HY, PC2506C, Actos.

6. **Shortlist (chi tiết ở Part 7):**
   1. Sulfonated anionic polymer (mới).
   2. Citric acid optimization (có sẵn).
   3. Commercial additive đã dùng ở HOYA (PC2506C, sau khi có TDS).
   4. SHMP (có sẵn, có điều kiện).
   5. Nonionic polymer Mw thấp (PEG/PVP/HEC, mới).

7. **Không có nồng độ nào được đề xuất sẵn.** Dose được xác định bằng:
   - D_sat (titration hấp phụ, mg/g SiO2);
   - tỷ lệ mol so với ion (Ba+Ca+Mg) đo thực tế trong slurry đã dùng;
   - khoảng trong patent chỉ dùng làm cận tham khảo.

---

# PART 2 — SCIENTIFIC LITERATURE REVIEW

> Chỉ liệt kê tài liệu đã xác minh tồn tại qua tra cứu (DOI/URL). Trường nào **không đọc được toàn văn** ghi "n/a – chưa đọc toàn văn" thay vì tự điền. Chi tiết trích dẫn ở Part 15.

| # | Tài liệu | Loại | Hệ thí nghiệm | Additive | Nồng độ | pH | Abrasive | Kết quả chính (theo abstract/claim) | Liên quan HOYA FP |
|---|---|---|---|---|---|---|---|---|---|
| L1 | US 9,053,736 B2 – Method for manufacturing an aluminosilicate glass substrate for hard disks | (A) patent | Polishing aluminosilicate glass HDD substrate | Polymer có nhóm sulfonic acid (vd β-naphthalenesulfonic acid–formaldehyde condensate), Mw 3,000–100,000; hằng số hấp phụ lên glass 1.5–5.0 L/g | Không đọc được giá trị cụ thể từ claim (cần đọc full text) | Claim pH 0.8–5 | Colloidal silica 5–200 nm, 1–20 wt% | Giảm waviness | **Rất cao**: cùng loại glass/abrasive/pH. Lưu ý: patent → có thể bị bảo hộ, cần kiểm tra FTO |
| L2 | US 9,038,417 – Method for producing glass substrate for magnetic disk (HOYA) | (A) patent | Mirror polishing glass HDD | H2SO4 + organic acid buffer (tartaric/maleic) | Ví dụ: H2SO4 0.15 mass% | ≤ 3 | Colloidal silica (vd 40 nm) | Buffer giữ pH ổn định trong polishing | **Rất cao**: xác nhận vai trò buffer hữu cơ trong slurry acid; giống citric hiện dùng |
| L3 | CN102863943B (Kao) | (A) patent | Polishing glass | Sulfonic-acid surfactant + acid tan tốt trong nước | n/a | 0–3 | Silica | n/a – chưa đọc toàn văn | Cao: hướng surfactant sulfonate ở pH acid |
| L4 | Particle size and surfactant effects on CMP of glass using silica-based slurry, *Applied Optics* 49(28), 2010 | (A) | CMP glass bằng silica slurry | Các loại surfactant | n/a | n/a | Silica (nhiều cỡ hạt) | RR phụ thuộc mạnh vào cỡ hạt và loại surfactant; Rq không phụ thuộc cỡ hạt mà phụ thuộc surfactant | Trung bình–cao: cho thấy surfactant tác động roughness. Tác giả chưa xác minh |
| L5 | Depasse & Watillon, *JCIS* 33 (1970) 430 | (B) | Amorphous silica hydrosol + cation kim loại kiềm | Muối kiềm | Thay đổi | Nhiều pH | Silica | Silica bền ở vùng pH phù hợp kể cả khi điện ly rất cao; keo tụ thường thuận nghịch; cơ chế hút giải thích bằng acid–base bonding, không phải vdW | Cao: giải thích vì sao slurry pH thấp + Na2SO4 vẫn bền |
| L6 | Kobayashi et al., *Langmuir* 21 (2005) 5761 | (B) | Aggregation/charging colloidal silica theo cỡ hạt | KCl | Thay đổi | Thay đổi | Silica | Aggregation và charging phụ thuộc cỡ hạt; vai trò của nồng độ muối (chi tiết: n/a – chưa đọc toàn văn) | Trung bình: phương pháp đo aggregation kinetics |
| L7 | Metin et al., *J. Nanopart. Res.* 13 (2011) 839 | (B) | Silica nanoparticle trong brine | NaCl, CaCl2, MgCl2, BaCl2 | Thay đổi (CSC) | Thay đổi | Silica | Mg²⁺, Ca²⁺, Ba²⁺ mất ổn định mạnh hơn Na⁺; CSC phụ thuộc loại ion và nhiệt độ | **Cao**: ion leach từ HPG1 (Ba, Ca, Mg) là nguy cơ cho slurry theo life |
| L8 | Trompette & Meireles, *JCIS* 263 (2003) 522 | (B) | Gelation colloidal silica đậm đặc | Muối khác nhau | n/a | n/a | Silica (Ludox) | Ion-specific effect trên tốc độ gel hóa (Hofmeister) | Trung bình: chọn ion (Na/K, SO4/…) có ý nghĩa |
| L9 | van der Linden et al., *J. Phys. Chem. Lett.* (2015) – Microscopic origin of Hofmeister effect in gelation of colloidal silica | (B) | Gel hóa silica | LiCl … CsCl | n/a | n/a | Silica | Thời gian gel thay đổi > 4 bậc khi đổi cation hóa trị 1 | Trung bình |
| L10 | Rubio & Kitchener, *JCIS* 57 (1976) 132 | (B) | PEO flocculant trên silica | PEO | n/a | Thay đổi | Silica | Cơ chế hấp phụ PEO trên silica (H-bond với silanol), phụ thuộc pH | Cao: cảnh báo nonionic polymer gây bridging ở pH thấp |
| L11 | Kawasaki & Kobayashi, *Colloids Surf. A* (2018), DOI 10.1016/j.colsurfa.2017.10.033 | (B) | PEO + silica nanoparticle | PEO | n/a | Thay đổi | Silica | Ái lực hấp phụ phụ thuộc pH; gel relaxation dài hơn ở pH thấp | Cao |
| L12 | Hommel, *Z. Phys. Chem.* 215 (2001) 593 | (B) | PEO trên silica, spin-label | PEO | n/a | Thay đổi | Silica | Hấp phụ PEO theo pH (n/a chi tiết) | Trung bình |
| L13 | Robin et al. – PMAA adsorption on functionalized silica (HAL hal-03576299) | (B) | PMAA trên silica nanoparticles | PMAA | n/a | 3 mức, gồm pH 3 | Silica | Hấp phụ mạnh hơn ở pH 3 | Cao: polycarboxylate **có hấp phụ** ở pH thấp → nguy cơ bridging |
| L14 | Choi, Lee, Abiade, Singh, *J. Electrochem. Soc.* 151(3) (2004) G185 | (C) | Dielectric (SiO2) CMP | Muối ion (LiCl, NaCl, KCl…) | Thay đổi | n/a | Silica | Thêm muối làm tăng RR oxide, roughness ít thay đổi; giải thích bằng giảm đẩy tĩnh điện | Trung bình: IS tăng (Na2SO4, ion leach) có thể ảnh hưởng RR; hệ wafer oxide, không phải glass |
| L15 | Influence of ionic strength and pH on SiO2 polishing behaviour of slurries based on pure silica suspensions (MRS Proc.) | (C) | SiO2 CMP | Ionic strength | n/a | Thay đổi | Silica | n/a – chưa đọc toàn văn | Trung bình |
| L16 | Amjad, *Water Treatment* 9 (1994) 47 – Inhibition of BaSO4 precipitation | (D) | Kết tủa BaSO4 | PAA (Mw 800–20,000), polymaleic, phosphonate, polyphosphate | Thay đổi | Thay đổi | — | Hiệu quả phụ thuộc nhóm chức, Mw, nồng độ; PAA tối ưu ở Mw ≈ 2,000 | Trung bình: chỉ có ý nghĩa nếu BaSO4 được xác nhận |
| L17 | US 4,710,303 – Low Mw polyvinyl sulfonate for low pH BaSO4 scale control | (D) patent | Scale BaSO4 ở pH thấp | Polyvinyl sulfonate | n/a | **< 4** | — | Inhibitor thông thường kém dần khi pH giảm; PVS hiệu quả ở pH < 4 | **Cao** cho giả thuyết Ba (pH RS-F 2–4) |
| L18 | US 5,486,294 – Inhibiting BaSO4/SrSO4 scale at low pH | (D) patent | Scale | Polyepoxysuccinic acid (PESA) | n/a | < ~4 | — | PESA hiệu quả ở pH thấp | Trung bình |
| L19 | Iler, *The Chemistry of Silica*, Wiley 1979, ISBN 978-0-471-02404-0 | (B) sách | — | — | — | — | — | Tài liệu chuẩn về silica: solubility, polymerization, ổn định sol theo pH | Cao. Lưu ý: khoảng pH "metastable ~2, gel nhanh nhất ~5–6" cần đối chiếu đúng trang |
| L20 | US 8,821,215 B2 – Polypyrrolidone polishing composition (và các patent PVP silica) | (C) patent | CMP | PVP | Patent khác nêu ~0.005–0.8 wt% PVP; dư PVP gây kết tủa silica không thuận nghịch | n/a | Silica | Giảm tái bám debris, cải thiện roughness | Trung bình: hướng defect; cảnh báo overdose |

**Khoảng trống trong literature [CF]:**
- Không tìm thấy bài peer-reviewed nào nghiên cứu **trực tiếp** additive cho colloidal silica ở pH 2–4 trên aluminosilicate/HDD glass. Bằng chứng nhóm (A) chủ yếu là **patent**, vốn không có đối chứng thống kê đầy đủ.
- ⇒ Mọi ứng viên đều cần **[EV]** tại HOYA.

---

# PART 3 — ADDITIVE CANDIDATE DISCOVERY

Các mức đánh giá (Cao/TB/Thấp) là **đánh giá chuyên môn dựa trên cơ chế và tài liệu**, không phải dữ liệu đo.

### GROUP 1 — Available at HOYA (có cơ sở để xem xét)
| Candidate | Class | Mechanism | Expected benefit | Evidence | SiO2 compat. | pH sensitivity | RR impact | Surface risk | Safety | Priority |
|---|---|---|---|---|---|---|---|---|---|---|
| **Citric acid monohydrate** | Organic acid / chelant / buffer | Buffer pH (pKa ≈ 3.1/4.8/6.4); tạo phức Ca²⁺/Mg²⁺ (yếu ở pH 2–3 do chủ yếu dạng H3Cit) | Ổn định pH theo slurry life; giảm một phần ion tự do | L2 (buffer hữu cơ trong HOYA patent); đang dùng tại RS-F [CF] | Tốt (đang dùng) | Cao: khả năng tạo phức tăng theo pH | Trung tính/thấp [SH] | Thấp | Thấp | **P1** (reference + tối ưu dose) |
| **SHMP** | Polyphosphate (inorganic dispersant/sequestrant) | Sequester Ca/Mg; threshold inhibition | Giảm ion đa hóa trị tự do | Kiến thức chuẩn về sequestration; L16 (polyphosphate có trong danh sách inhibitor BaSO4) | TB: hấp phụ lên silica yếu (không có site kim loại) [SH]; có thể hấp phụ vào site Al/Ca trên glass [SH] | **Cao**: thủy phân → orthophosphate nhanh hơn ở pH thấp → mất tác dụng theo thời gian [CF – hóa học polyphosphate] | Chưa rõ [EV] | Tăng IS; P vào nước thải | Thấp | **P2** (có điều kiện) |
| Trisodium phosphate | Phosphate salt | Ở pH 2–4 chuyển thành H2PO4⁻/H3PO4 → buffer, tăng IS | — (đã có trong buffer) | [CF] đang dùng | Tốt | — | — | — | Kiềm mạnh khi pha (bỏng) | Không phải ứng viên mới: chỉ là biến buffer |
| Sulfuric acid | pH modifier | Chỉnh pH | — | [CF] đang dùng | Tốt | — | pH ảnh hưởng RR | Nguồn SO4²⁻ cho BaSO4 [SH] | Ăn mòn | Không phải additive: là biến "pH/anion" (Part 4) |

### GROUP 2 — Potentially available / need verification (cần TDS/SDS)
| Candidate | Thông tin hiện có | Cần xác minh | Priority |
|---|---|---|---|
| **PC2506C** | Đã dùng 0.5% (50 ml) cho H10-N105Z ở pH 4 [CF – 01] | Thành phần, nhóm chức, Mw, active %; lý do áp dụng cho N105Z; dữ liệu nội bộ trước/sau | **P1** (đường nhanh nhất vì đã chạy production) |
| **Actos** | Mẫu do user cung cấp, không được giả định là PAA | TDS: polymer gì (carboxylate/sulfonate/copolymer), Mw, active %, ion form | P2 (lên P1 nếu là sulfonate/AMPS copolymer) |
| **EFFECT G-AD18-HY** | Tên thương mại, chưa rõ thành phần | TDS/SDS; xác định là additive, abrasive hay chất xử lý khác | Chưa xếp hạng |
| DGS-G0901 / SIH-18PH | Là **abrasive** (colloidal silica) | Tính chất lot (D50, surface treatment, ion tạp, stabilizer có sẵn) | Không phải additive. Là biến kiểm soát |

### GROUP 3 — New chemical candidates
| Candidate | Class | Mechanism | Evidence | SiO2 compat. & pH | RR impact | Risk | Priority |
|---|---|---|---|---|---|---|---|
| **Sulfonated anionic polymer**: β-naphthalenesulfonate–formaldehyde condensate (NSF), sodium polystyrene sulfonate (PSS), AA/AMPS copolymer, polyvinyl sulfonate (PVS) | Polyelectrolyte strong-acid | −SO3⁻ ion hóa hoàn toàn ở pH 2–4 → electrosteric thật cho silica và glass; ức chế BaSO4 ở pH < 4 | L1 (A), L3 (A), L17 (D) | Cao [SH]; ít phụ thuộc pH | Có thể giảm RR nếu hấp phụ mạnh lên glass [SH]; L1 cho thấy được dùng ở polishing glass | Overdose → depletion flocculation [SH]; COD nước thải; IP/FTO | **P1** |
| **Phosphonates** (HEDP, ATMP, DTPMP) | Chelant / threshold inhibitor | Tạo phức Ca/Mg/Ba; ức chế kết tủa | L16 (D); patent nêu phosphonate hạn chế ở pH < 4–5 (L17 context) | TB; hiệu quả giảm mạnh ở pH 2–3 [SH] | Chưa rõ | P trong nước thải | P3 |
| **Polyepoxysuccinic acid (PESA)** | Polycarboxylate không chứa P, phân hủy sinh học | Ức chế BaSO4/SrSO4 ở pH thấp | L18 (D) | Chưa có dữ liệu với silica [EV] | Chưa rõ | Thấp | P3 |
| **Nonionic polymer Mw thấp**: PEG, PVP, HEC | Polymer H-bond | Hấp phụ lên silanol (mạnh ở pH thấp) → lớp steric trên hạt và trên glass → giảm tái bám debris, cải thiện roughness/defect | L10, L11 (B); L20 (C) | Phức tạp: ở độ phủ thấp gây **bridging**, ở độ phủ cao mới ổn định [SH] | Thường giảm RR (lớp bôi trơn) [SH] | Kết tủa không thuận nghịch khi dư (L20); có thể bám filter 0.1 µm | P2 (cho mục tiêu defect/scratch) |
| **Nonionic surfactant** (polyoxyethylene alkyl ether…) | Surfactant | Wetting, hấp phụ lên silica/glass | L4 (A) | Phụ thuộc HLB/pH [EV] | Ảnh hưởng RR mạnh (L4) | Tạo bọt trong tuần hoàn; residue | P3 |
| Tartaric / maleic acid | Organic acid buffer | Buffer pH thay hoặc bổ sung citric | L2 (A, HOYA patent) | Tốt | Trung tính | Thấp | P3 (thay thế nếu citric có vấn đề) |
| EDTA | Chelant mạnh | Phức Ca/Mg/Ba | Kiến thức chuẩn | **Không phù hợp ở pH 2–3**: dạng acid H4EDTA tan rất kém → nguy cơ kết tủa [CF] | — | Kết tủa, defect | Loại |

---

# PART 4 — REVIEW OF AVAILABLE HOYA CHEMICALS

| # | Hóa chất | Phù hợp làm FP additive? | Lý do khoa học | Bằng chứng với SiO2 | RR | Aggregation risk | Viscosity | Ảnh hưởng glass | Compatibility risk | Lab screening? |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **SHMP** | **Có điều kiện** | Sequestrant Ca/Mg; chỉ có ý nghĩa nếu ion đa hóa trị được xác nhận là vấn đề | Gián tiếp (D) | Chưa rõ | Tăng IS; khi thủy phân → orthophosphate, có thể tạo Ca/Ba phosphate kết tủa [SH] | Không đáng kể | Có thể hấp phụ lên site Al/Ca của glass [SH] | Thủy phân theo thời gian/nhiệt độ ở pH thấp | **Có**, nhánh "sequestrant", kèm đo thủy phân (orthophosphate) theo thời gian |
| 2 | **Trisodium phosphate** | Không (đã là thành phần buffer) | Ở pH 2–4 chỉ là nguồn phosphate/Na⁺ | — | — | Tăng IS | — | — | Pha với acid sinh nhiệt | Chỉ dùng như **biến buffer** trong REF-IS |
| 3 | **Citric acid** | **Có** (reference) | Buffer + chelant yếu ở pH 2–3, tăng dần tới pH 4 | (A) gián tiếp L2; đang dùng | Trung tính | Thấp | Không | Có thể tăng leach cation từ glass nhờ tạo phức [SH] → cần kiểm tra Ra | Thấp | **Có**: dose-response quanh mức hiện tại 0.65% (đã có cơ sở production) |
| 4 | **Ascorbic acid** | **Không** | Chất khử; silica và glass không có cặp redox cần xử lý. Chỉ có ý nghĩa nếu phát hiện nhiễm Fe³⁺ gây defect | Không | — | Sản phẩm oxy hóa (dehydroascorbic, phân hủy) thay đổi theo thời gian | — | — | **Không pha cùng H2O2** (phản ứng redox) | Không. Chỉ xem lại nếu ICP cho thấy Fe cao và có liên hệ defect |
| 5 | **Erythorbic acid** | **Không** | Đồng phân của ascorbic, cùng lý do | Không | — | Như trên | — | — | Như trên | Không |
| 6 | **H2O2 (50%)** | **Không** | Không có đích oxy hóa trên SiO2/glass; không có cơ chế cải thiện dispersion silica | Không có bằng chứng cho silica–glass | Không có cơ chế tăng | Phân hủy sinh O2 → bọt khí trong tuần hoàn [SH] | — | — | **Oxidizer mạnh**: không pha với chất hữu cơ (citric, polymer, IPA, ascorbic). EHS | **Không**. Chỉ kiểm tra **H2O2 tồn dư** từ carrier ngâm H2O2 (01) có mang vào slurry hay không |
| 7 | **KOH (86% / 48%)** | **Không** (trong slurry acid) | Nâng pH đưa slurry về vùng kém bền (gần pH 5–6, L19) [SH]; tăng K⁺ | Có (L5: hành vi cation kiềm) | — | **Cao** nếu pH trôi lên | — | Ăn mòn glass ở pH cao | Trung hòa acid sinh nhiệt mạnh | Không. Chỉ dùng làm base để làm **REF-pH** nếu cần tăng pH có kiểm soát |
| 8 | **CEOLUS RC-591** (MCC + Na-CMC) | **Không** | Suspending agent: giảm lắng nhờ **viscosity/network**, không cải thiện dispersion hạt (đúng trường hợp "viscosity-induced settling reduction"). CMC (carboxylate) gần như không ion hóa ở pH 2–4 → khả năng bridging [SH] | Không | Tăng viscosity → thay đổi hydrodynamic, RR khó dự đoán | Bridging | **Tăng mạnh** | Hạt cellulose có thể gây defect/residue | **Nghẹt filter 0.1 µm** gần như chắc chắn [SH] | Không |
| 9 | **CATALOID SIH-18PH** | Không phải additive: là **abrasive** | — | — | — | — | — | — | — | Dùng làm **nền** cho mọi thí nghiệm. Cần CoA từng lot |
| 10 | **EFFECT G-AD18-HY** | **Chưa xác định** | Không có thông tin thành phần | — | — | — | — | — | — | Chỉ sau khi có TDS/SDS |
| — | IPA | Không | Dung môi; giảm sức căng bề mặt; không có cơ chế ổn định silica có bằng chứng | Không | — | Có thể thay đổi hydration silica [SH] | — | — | **Dễ cháy** (EHS); bay hơi khi tuần hoàn | Không |
| — | Fluorosilicic acid | **Không – cấm test trực tiếp** | Nguồn fluoride → ăn mòn glass, tạo HF; độc | — | — | — | — | **Ăn mòn glass**, thay đổi Ra/defect | EHS nghiêm trọng | Không, nếu chưa có đánh giá EHS và phê duyệt |
| — | SHOROX A-10, LUMINOX TE-98 | Không phải additive (abrasive CeO2 của công đoạn khác) | Ngoài phạm vi (không CeO2) | — | — | — | — | — | — | Không |
| — | FO#1000, Brown fused alumina A#800 | Không phải additive (lapping abrasive) | — | — | — | — | — | Nguy cơ scratch nghiêm trọng nếu nhiễm vào FP | Kiểm soát nhiễm chéo | Không |

---

# PART 5 — SCIENTIFIC MECHANISM ANALYSIS

### 5.A Particle surface chemistry
- **Silanol:** bề mặt silica có các nhóm ≡Si–OH. IEP/PZC của silica thấp (thường được báo cáo quanh pH 2–3) **[CF – kiến thức chuẩn]**.
  - Ở pH 2–4: mật độ ≡Si–O⁻ thấp → |zeta| nhỏ.
  - Debye length ngắn vì ionic strength cao (buffer + Na2SO4 + H2SO4).
  - ⇒ Lực đẩy điện tĩnh **gần như không đủ** để giải thích độ bền [SH].
- **Vì sao slurry vẫn bền:** lớp hydration/"gel layer" của silica tạo lực đẩy ngắn (non-DLVO) [SH, L5]. Trong khi đó, độ bền ở pH 5–6 thấp vì silanol ion hóa một phần, tạo cầu nối siloxane giữa các hạt (L19) [SH – cần đối chiếu Iler].
- **Glass HPG1 không phải SiO2 tinh khiết:** báo cáo W37 xác nhận có Ba, Ca, Mg [CF]. Ở pH acid, cation modifier bị leach có chọn lọc, để lại lớp silica hydrat hóa (glass corrosion literature, D) [SH]. Hệ quả:
  - (i) bề mặt glass được polish là lớp silica-rich đã bị hydrat hóa → tương tác silica–glass giống silica–silica;
  - (ii) ion leach tích lũy trong slurry tuần hoàn theo slurry life.

### 5.B Particle interaction
| Lực | Ở pH 2–4, IS cao | Ảnh hưởng của additive |
|---|---|---|
| Van der Waals | Không đổi theo pH (Hamaker silica–nước nhỏ) | — |
| Electrostatic | Yếu (charge thấp, Debye ngắn) | Chỉ **strong-acid polymer** (−SO3⁻) tăng được charge thật ở pH 2–4 |
| Hydration (non-DLVO) | Cơ chế ổn định chính [SH] | Cation đa hóa trị phá lớp hydration (L7) [SH] |
| Steric | Chỉ có khi polymer hấp phụ đủ phủ | PEG/PVP/HEC (H-bond), polymer sulfonate |
| Bridging flocculation | Rủi ro khi polymer Mw cao, độ phủ thấp | PAA/CMC (dạng proton ở pH < 4.5) và PEO đều H-bond với silanol (L10, L13) |
| Depletion flocculation | Khi polymer **không hấp phụ** ở nồng độ cao | Polyelectrolyte dư (L13 context) |

### 5.C Solution chemistry
- **pH:** quyết định mức ion hóa của silanol, polymer, chelant. pH trôi theo slurry life (auto-refill H2SO4 3–13 ml/batch [CF]) → thành phần thay đổi theo life.
- **Ionic strength:** tăng IS làm nén double layer. Trong CMP oxide, IS tăng **làm tăng RR** (L14) [SH (C)]. Nhưng IS quá cao cộng với cation đa hóa trị làm mất ổn định (L7).
- **Dissolved ions:** Na⁺, K⁺ (nếu dùng KOH ở đâu đó), Ba²⁺/Ca²⁺/Mg²⁺ leach, Al³⁺ (aluminosilicate), Si(OH)4 hòa tan, SO4²⁻, PO4 species, citrate.
  - **BaSO4 có Ksp rất thấp (~10⁻¹⁰)** [CF]. Slurry có sẵn SO4²⁻ → Ba²⁺ leach có khả năng kết tủa [SH].
  - Hiện **chưa có số đo ion** → [EV].
- **Temperature:** plate ~22 °C, slurry có thể nóng lên khi tuần hoàn. Nhiệt độ ảnh hưởng tốc độ leach, tốc độ thủy phân SHMP và CSC (L7).
- **Slurry aging:** silica hòa tan/tái kết tủa (Ostwald ripening), hạt kết tụ dần, debris glass tích lũy. Slurry bị loại sau 2 ngày [CF] → cửa sổ thời gian của lab test nên bao trùm 0–48 h.

### 5.D Polishing mechanism (silica–glass)
- **Removal:** hạt silica + bề mặt glass đã hydrat hóa → hình thành liên kết Si–O–Si tạm thời và cắt cơ học lớp mềm. RR phụ thuộc: số hạt tiếp xúc hiệu dụng × lực trên mỗi hạt × tốc độ tạo lớp hydrat (chemistry) [SH; mô hình tổng quát CMP].
- **Pad:** hạt bị giữ trong pore/asperity. Kết tủa (BaSO4) hoặc gel silica làm nghẹt pore → ít hạt hoạt động → RR giảm (giả thuyết W37) [SH].
- **Friction:** polymer hấp phụ tạo lớp boundary lubrication → giảm friction → có thể giảm RR nhưng cũng giảm scratch [SH].

### 5.E Ba câu hỏi bắt buộc
1. **Vì sao additive cải thiện stability nhưng giảm RR?**
   - Cùng một cơ chế hấp phụ: polymer phủ lên hạt (tăng đẩy giữa các hạt) **và** phủ lên glass/pad.
   - Lớp phủ làm giảm tiếp xúc trực tiếp silanol của hạt với lớp hydrat của glass, tăng đẩy giữa hạt và glass, và bôi trơn.
   - ⇒ Số "chemical contact" giảm → RR giảm. Đây là trade-off vốn có của adsorbing additive [SH; L1 dùng chính đại lượng adsorption constant lên glass làm thông số thiết kế].
2. **Vì sao hạt nhỏ hơn không nhất thiết cho RR cao hơn?**
   - Ở cùng % khối lượng, hạt nhỏ có số hạt nhiều hơn nhưng lực/độ sâu tác động mỗi hạt nhỏ hơn. Cơ chế chuyển từ "indentation" sang "surface-area control" (L4).
   - D50 nhỏ đi do **phá aggregate mềm** có thể làm mất các cụm hạt vốn đóng góp phần lớn removal.
   - Hạt quá nhỏ dễ bị "chìm" trong asperity pad, không chịu tải [SH].
3. **Vì sao thay đổi pH làm slurry bền hơn hoặc kém bền hơn?**
   - Silica có độ bền **không đơn điệu** theo pH: metastable quanh pH ~2, kém bền nhất quanh pH 5–6, bền điện tĩnh ở pH kiềm (L19) [SH – xác minh trang Iler].
   - Ở pH 2–4, tăng pH làm tăng charge nhưng tiến gần vùng gel. Đồng thời ion hóa của polymer/chelant thay đổi (citric, PAA, CMC), nên cùng một additive có thể chuyển từ stabilizer thành flocculant.

---

# PART 6 — ADDITIVE COMPARISON MATRIX

### 6.1 Phương pháp chấm điểm
- Mỗi tiêu chí chấm **1–5** (5 = tốt nhất cho HOYA FP).
- Mỗi ô chấm kèm **Evidence level**: E3 = có dữ liệu hệ (A) hoặc HOYA; E2 = (B)/(C); E1 = (D) hoặc chỉ suy luận cơ chế; E0 = không có thông tin.
- **Không đánh đồng thiếu bằng chứng với hiệu quả kém.** Ô thiếu dữ liệu ghi điểm trung tính 3 và gắn **E0**. Uncertainty được báo cáo riêng.
- Trọng số (tổng 100), cơ sở chọn: ưu tiên của user (evidence → SiO2 compatibility → stability → RR → surface → safety → availability → feasibility) và mục tiêu thực tế RS-F (ổn định theo slurry life):

| Tiêu chí | W | Tiêu chí | W |
|---|---|---|---|
| 1 Scientific evidence | 12 | 8 Polishing rate potential | 10 |
| 2 SiO2 compatibility (pH 2–4) | 12 | 9 Surface quality risk | 10 |
| 3 Dispersion improvement | 8 | 10 Chemical stability (aging, hydrolysis) | 8 |
| 4 Sedimentation reduction | 3 | 11 Safety | 7 |
| 5 Particle size stability (theo slurry life) | 8 | 12 Availability at HOYA | 4 |
| 6 pH sensitivity (ít nhạy = điểm cao) | 5 | 13 Cost | 3 |
| 7 Viscosity impact (ít = cao) | 3 | 14 Implementation complexity (đơn giản = cao) | 7 |

Sedimentation chỉ có trọng số 3: colloidal silica ít lắng, và giảm lắng có thể là "false stability".

### 6.2 Ma trận (điểm 1–5 / evidence level) — đánh giá chuyên môn, cần cập nhật sau lab
| Tiêu chí (W) | Sulfonated polymer | Citric (opt.) | PC2506C* | SHMP | Nonionic polymer | Phosphonate | RC-591 | H2O2 |
|---|---|---|---|---|---|---|---|---|
| Evidence (12) | 4/E3† | 4/E3 | 3/E0 | 2/E1 | 3/E2 | 2/E1 | 1/E1 | 1/E1 |
| SiO2 compat. (12) | 4/E3 | 5/E3 | 3/E0 | 3/E1 | 3/E2 | 3/E1 | 2/E1 | 2/E1 |
| Dispersion (8) | 4/E2 | 3/E1 | 3/E0 | 3/E1 | 3/E2 | 3/E1 | 1/E1 | 1/E1 |
| Sedimentation (3) | 3/E1 | 3/E0 | 3/E0 | 3/E0 | 3/E2 | 3/E0 | 5/E1 | 3/E0 |
| PSD stability (8) | 4/E1 | 3/E1 | 3/E0 | 3/E1 | 3/E2 | 3/E1 | 1/E1 | 2/E1 |
| pH sensitivity (5) | 5/E2 | 2/E3 | 3/E0 | 2/E2 | 3/E2 | 2/E1 | 2/E1 | 3/E0 |
| Viscosity (3) | 4/E1 | 5/E3 | 3/E0 | 5/E1 | 3/E2 | 5/E1 | 1/E1 | 5/E1 |
| RR potential (10) | 3/E2 | 4/E3 | 3/E0 | 3/E0 | 2/E2 | 3/E0 | 2/E1 | 2/E1 |
| Surface risk (10) | 4/E3 | 4/E3 | 4/E1‡ | 3/E1 | 4/E2 | 3/E1 | 1/E1 | 2/E1 |
| Chem. stability (8) | 4/E1 | 4/E2 | 3/E0 | 2/E2 | 4/E1 | 4/E1 | 3/E1 | 1/E2 |
| Safety (7) | 4/E1 | 5/E3 | 3/E0 | 4/E2 | 4/E1 | 4/E1 | 4/E1 | 1/E3 |
| Availability (4) | 1/E3 | 5/E3 | 5/E3 | 5/E3 | 1/E3 | 1/E3 | 5/E3 | 5/E3 |
| Cost (3) | 3/E1 | 5/E1 | 3/E0 | 5/E1 | 3/E1 | 3/E1 | 3/E1 | 4/E1 |
| Complexity (7) | 3/E1 | 5/E3 | 5/E3 | 3/E1 | 3/E1 | 3/E1 | 1/E1 | 2/E1 |
| **Weighted score (/5)** | **3.70** | **4.07** | **3.32** | **3.02** | **3.07** | **2.96** | **1.98** | **2.00** |
| Tỷ lệ ô E0 (uncertainty) | 0% | 7% | **79%** | 7% | 0% | 7% | 0% | 7% |

\* PC2506C: hầu hết ô E0 → **điểm không phản ánh hiệu quả**, chỉ phản ánh việc thiếu thông tin.
† Evidence E3 vì có patent hệ (A) (L1); patent không phải peer-reviewed.
‡ PC2506C đã chạy production cho N105Z → không có báo cáo surface NG (E1, cần dữ liệu).

**Diễn giải:**
- Citric acid điểm cao chủ yếu do **feasibility/evidence của chính nó**, không có nghĩa là có tác dụng mới (đang dùng sẵn).
- Sulfonated polymer có điểm **kỳ vọng kỹ thuật** cao nhất (dispersion, pH-insensitive, cơ chế BaSO4 ở pH thấp) nhưng availability thấp.
- RC-591 và H2O2 bị loại theo cả cơ chế lẫn điểm.

---

# PART 7 — TOP 3–5 ADDITIVE RECOMMENDATIONS

| Rank | Additive | Vai trò mục tiêu | Lý do chọn | Điều kiện / gate |
|---|---|---|---|---|
| 1 | **Sulfonated anionic polymer** (ứng viên: NSF condensate, PSS, AA/AMPS copolymer, PVS; Mw tham chiếu 3,000–100,000 theo L1) | Electrosteric thật ở pH 2–4 + ức chế BaSO4 + giảm waviness | Bằng chứng gần hệ nhất (L1 glass + silica + acid; L17 BaSO4 pH < 4) | Lấy mẫu từ supplier; kiểm tra FTO patent L1; đo adsorption lên silica và glass |
| 2 | **Citric acid optimization** (có sẵn) | Buffer pH theo slurry life + chelant | Đang dùng, cùng hướng với HOYA patent L2; chi phí và rủi ro thấp | Dùng kết quả đánh giá "citric acid mới" hiện có; dose-response quanh mức hiện tại |
| 3 | **PC2506C** (có sẵn) | Chưa rõ, cần TDS | Đã dùng ở N105Z → đường triển khai nhanh nhất | **Gate: TDS**. Nếu là sulfonate/AMPS → nhập vào Rank 1 |
| 4 | **SHMP** (có sẵn) | Sequestrant Ca/Mg | Có sẵn, rẻ | **Gate:** ICP xác nhận ion đa hóa trị tích lũy theo slurry life; đo thủy phân |
| 5 | **Nonionic polymer Mw thấp** (PEG/PVP/HEC) | Giảm scratch/defect, roughness | L4, L20; liên quan vấn đề OSA/Z-channel của HLAO (deck v20) | Chỉ khi mục tiêu defect được ưu tiên; kiểm tra bridging và filter 0.1 µm |

Actos: đánh giá lại sau khi có TDS. Nếu là polycarboxylate thuần, xếp sau Rank 5 vì gần như không ion hóa ở pH < 4.5 (L13, L19 context).

---

# PART 8 — LAB SCREENING MATRIX

### 8.1 Nền thí nghiệm (base slurry)
- **REF:** đúng công thức RS-F hiện hành của item mục tiêu (lấy từ condition sheet, 01): abrasive lot cố định, cùng % solid, buffer, Na2SO4 và pH target. **Không tự đặt công thức mới.**
- **Hai matrix:**
  - **M1 = slurry tươi:** đánh giá dispersion.
  - **M2 = slurry đã dùng:** lấy từ production tại slurry life ~#20–30, đúng vùng ExDO drop. Đánh giá khả năng phục hồi/ổn định trong môi trường có ion và debris thật.
  - Không spike muối Ba hòa tan (độc) khi chưa có EHS. Nếu cần model matrix, chỉ spike ở mức **bằng mức ICP đo được**.

### 8.2 Controls bắt buộc
| Control | Mục đích |
|---|---|
| REF | Baseline |
| **REF-pH** | Nếu additive làm đổi pH: chỉnh REF về **cùng pH** với Test bằng cùng acid (H2SO4) → tách hiệu ứng pH |
| **REF-IS** | Nếu additive đóng góp ion (Na-salt của polymer, SHMP): thêm Na2SO4 vào REF để **cùng conductivity/ionic strength** → tách hiệu ứng IS |
| Test-pH-adj | Test chỉnh pH về đúng pH target. Đây là điều kiện production thực tế vì pH được auto-refill |

### 8.3 Xác định dải nồng độ (không đặt tùy ý)
| Loại additive | Cách xác định | Mức screening |
|---|---|---|
| Polymer hấp phụ (sulfonate, nonionic) | **Adsorption titration**: thêm dần polymer vào slurry REF, ly tâm, đo polymer còn lại trong supernatant (TOC hoặc UV cho NSF/PSS) → isotherm → **D_sat (mg/g SiO2)**. Song song: đo PSD/turbidity theo dose để tìm vùng bridging | 0, 0.25, 0.5, 1, 2 × D_sat |
| Sequestrant/chelant (SHMP, citric, phosphonate) | ICP slurry M2 → n(Ba+Ca+Mg) mol/L → dose theo **tỷ lệ mol** | 0, 0.5, 1, 2 × stoichiometric (citric: quanh mức hiện tại 0.65%, tỷ lệ 0.5×/1×/1.5×) |
| Commercial (PC2506C) | Mức đang dùng ở N105Z (0.5%) làm điểm trung tâm | 0, 0.5×, 1×, 2× mức hiện dùng |

Khoảng trong patent (ví dụ PVP 0.005–0.8 wt%, L20) **chỉ dùng làm kiểm tra chéo cận trên**, không làm điểm thiết kế.

### 8.4 Ma trận screening (giai đoạn 1, OFAT dose-response)
| Run | Matrix | Additive | Dose | Controls kèm |
|---|---|---|---|---|
| 1–2 | M1, M2 | — | 0 | REF |
| 3–7 | M1 | Sulfonate #1 | 0.25–2 × D_sat | REF-pH, REF-IS ở dose cao nhất |
| 8–12 | M2 | Sulfonate #1 | như trên | như trên |
| 13–18 | M1, M2 | Citric | 0.5×, 1×, 1.5× | REF-pH |
| 19–24 | M1, M2 | PC2506C | 0.5×, 1×, 2× | REF-pH, REF-IS |
| 25–30 | M2 | SHMP | 0.5×, 1×, 2× stoich. | REF-IS |
| 31–36 | M1, M2 | Nonionic (1 loại) | 0.25–2 × D_sat | REF-pH |

Giai đoạn 2: 2 ứng viên tốt nhất × 2 dose × 2 pH (pH thấp/cao trong khoảng sản xuất của item) → full factorial 2³ có lặp lại.

### 8.5 Sample preparation & mixing sequence
1. Nước DI (ghi conductivity).
2. Acid/buffer (citric, Na3PO4, H2SO4) theo thứ tự SOP production.
3. Na2SO4.
4. **Additive pha loãng trước** (dung dịch stock, đo pH stock), thêm chậm dưới khuấy.
5. **Silica thêm sau cùng**, chậm, dưới khuấy (tránh shock pH/IS cục bộ lên hạt).
6. Chỉnh pH cuối cùng bằng H2SO4.

Nếu nghi ngờ thứ tự ảnh hưởng, đưa "additive trước/sau silica" thành 1 factor ở giai đoạn 2.

- **Mixing:** cùng thiết bị khuấy, cùng tốc độ, thời gian khuấy cố định cho mọi mẫu (lấy theo SOP mixing production nếu có, không tự đặt). Nhiệt độ 22 ± 2 °C hoặc theo nhiệt độ tank production. Ghi lại.
- **Shear aging (mô phỏng tuần hoàn):** khuấy liên tục hoặc bơm tuần hoàn qua lọc trong 48 h, song song với lưu tĩnh.

### 8.6 Measurement schedule
| Thời điểm | 0 h | 2 h | 8 h | 24 h | 48 h |
|---|---|---|---|---|---|
| pH, conductivity | ● | ● | ● | ● | ● |
| PSD (DLS: D10/D50/D90) | ● | ● | ● | ● | ● |
| Large particle count (LPC) / tail > 0.5 µm | ● |  | ● | ● | ● |
| Turbidity (kết tủa) | ● | ● | ● | ● | ● |
| Viscosity | ● |  |  | ● | ● |
| Zeta potential (nếu có) | ● |  |  | ● |  |
| Sedimentation / accelerated (ly tâm) | ● |  |  | ● | ● |
| Filterability (0.1 µm) | ● |  |  |  | ● |
| Orthophosphate (chỉ SHMP) | ● |  | ● | ● | ● |

48 h là mốc phù hợp vì slurry bị loại sau 2 ngày (01).

### 8.7 Replication
- ≥ 3 lần pha độc lập (independent preparations) cho mỗi điều kiện, không chỉ đo lặp 3 lần một mẫu.
- Thứ tự chạy ngẫu nhiên; REF chạy lại mỗi ngày (day block).
- n cuối cùng tính theo σ từ MSA (A4): n ≈ 2(z₁₋α/₂ + z₁₋β)²σ²/Δ².

### 8.8 Data template (một dòng / mẫu / thời điểm)
`Date | Operator | Run_ID | Prep_rep | Matrix(M1/M2) | Slurry_lot | Abrasive_lot | Additive | Additive_lot | Dose (mg/g SiO2 hoặc mol ratio) | pH_target | pH_meas | Cond (mS/cm) | Temp | Time_h | Storage(static/shear) | D10 | D50 | D90 | PDI | LPC>0.5µm | LPC>1µm | Turbidity | Viscosity(mPa·s, shear rate) | Zeta | Sediment_height/volume | Redispersion_score | Filter_time / ΔP | Ortho-P | Notes`

---

# PART 9 — LAB EVALUATION METHODOLOGY

### 9.1 Công thức
- Thay đổi kích thước theo thời gian: ΔD50(t) = D50(t) − D50(0); tốc độ aggregation k ≈ dD50/dt (hồi quy tuyến tính 0–48 h).
- Tail index = D90/D50, hoặc tốt hơn là LPC(>0.5 µm), vì **scratch liên quan đến đuôi phân bố**, không phải D50.
- Sediment fraction = V_sediment / V_total. Sedimentation rate = Δh/Δt (ống đong hoặc analytical centrifuge).
- Redispersion: số lần đảo chiều (hoặc thời gian lắc) để đồng nhất lại; sau đó đo lại PSD. PSD trở lại như ban đầu → aggregate mềm.
- ΔpH, Δconductivity theo thời gian.
- Filterability index = t(V) của Test / t(V) của REF, cùng thể tích qua 0.1 µm.
- Stability ratio thực nghiệm W ≈ k_fast / k (k_fast từ mẫu được làm mất ổn định cưỡng bức, nếu cần) [phương pháp L6].

### 9.2 Thống kê
- Mixed model: `Y ~ Additive × Dose × Time + (1|Prep_rep) + (1|Day)`.
- So sánh với REF: Dunnett.
- Kết luận "không tệ hơn REF" (pH drift, viscosity): TOST/equivalence với margin thỏa thuận trước.
- Dose-response: hồi quy (tuyến tính, bậc 2 hoặc 4PL) để xác định dose tối ưu.

### 9.3 Biểu đồ
- D50 và LPC theo thời gian (mỗi dose một đường, REF đậm).
- Dose-response tại 24 h và 48 h.
- Interaction plot pH × additive.
- Box plot theo replicate.
- Overlay PSD.

### 9.4 Nhận diện hiện tượng
| Hiện tượng | Dấu hiệu |
|---|---|
| **Stable dispersion** | D50, LPC, turbidity không đổi theo thời gian; không lắng; filterability ≈ REF; viscosity ≈ REF |
| **Aggregation** (thuận nghịch / không) | D50, D90, LPC tăng dần; PSD lệch sang phải; redispersion đưa PSD về lại → aggregate mềm |
| **Flocculation** (bridging) | Tăng nhanh ở dose thấp-trung bình rồi giảm ở dose cao; floc xốp, sediment thể tích lớn, dễ redisperse; viscosity có thể tăng |
| **Sedimentation** | Cột trong ở trên, lớp đặc ở đáy; nếu kèm D50 tăng → do aggregation |
| **Viscosity-induced settling reduction** | Lắng giảm **nhưng** viscosity tăng rõ và D50/LPC không cải thiện (hoặc xấu đi) → "false stability" (điển hình RC-591) |
| **Kết tủa ion** (BaSO4…) | Turbidity tăng mà D50 của silica không đổi; LPC tăng ở vùng hạt lớn; EDX của cặn có Ba/S |

**Nguyên tắc:** sedimentation thấp chỉ được tính là cải thiện khi đồng thời D50/LPC không xấu đi **và** viscosity không tăng vượt margin.

### 9.5 Acceptance criteria (lab → machine)
| Tiêu chí | Ngưỡng |
|---|---|
| ΔD50(48 h), ΔLPC(48 h) | Thấp hơn REF một lượng > 2σ_measurement, với p < 0.05 (Dunnett) |
| pH drift, viscosity | Tương đương REF (TOST) |
| Filterability | Không xấu hơn REF |
| Điều kiện kèm theo | Không có dấu hiệu bridging trong dải dose ±50% quanh dose chọn (robustness); M2 cải thiện rõ hơn hoặc bằng M1 (vì mục tiêu là slurry life) |
| Chọn dose | Desirability tổng hợp các tiêu chí trên, ưu tiên dose **thấp nhất** đạt yêu cầu (giảm rủi ro RR) |

---

# PART 10 — POLISHING PERFORMANCE TEST PLAN

### 10.1 Thiết kế
- **Program khóa:** dùng một program duy nhất (Ref hoặc Cond 4, theo quyết định Session 2), không đổi trong suốt test.
- **Paired MC design:** chia MC cùng line, cùng item, cùng pad type thành cặp (Test/Ref) chạy **đồng thời**. Đổi vai trò Test/Ref sau mỗi pad life (crossover) → khử hiệu ứng MC.
  - Phương án thay thế khi ít MC: **A-B-A** trên cùng MC (Ref → Test → Ref) qua các pad life.
- **Đơn vị thí nghiệm = 1 slurry life (30 batch)**, không phải 1 batch, vì additive tác động theo slurry life.
  - Tối thiểu: 1 pad life/MC × ≥ 3 cặp MC (theo cách lặp lại của W37/4M).
  - n chính xác tính theo σ của SR/ExDO giữa các slurry life.
- **Không chạy đồng thời với test program (Session 2) trên cùng MC.**

### 10.2 Input ghi nhận
Additive type/lot/dose; slurry concentration; pH (đo, refill ml); slurry life; MC; pad life (H); dressing history; product/item; program version; carrier thickness; plate temperature.

### 10.3 Output & sampling (theo QC flow hiện có, file Ins)
| Output | Tần suất |
|---|---|
| Stock removal / PR | Mọi batch |
| ExDO / Dub off (Microxam) | Slurry #1, 5, 10, 15, 20, 25, 30; 4 pcs (2 IN / 2 OUT) |
| Ra/Rq, HMS Wq/SectorMax | 2 pcs/ngày + slurry #1 và #25–30 |
| MW/NW (AVT) | 2 pcs/ngày |
| OSA defect, Z-channel, NRD, AOI | Theo QC flow |
| Slurry (pH, conductivity, PSD/LPC, ICP) | Slurry #1, 10, 20, 30 |

### 10.4 Thống kê
- `Y ~ Additive + slurry_life + pad_life + Additive×slurry_life + (1|MC) + (1|Pad_ID)`.
- **Additive × slurry_life** là hiệu ứng mục tiêu: slope PR theo slurry life phẳng hơn.
- Non-inferiority cho PR, defect, Ra.
- Superiority cho slope PR/SR theo slurry life và cho Std ExDO.

### 10.5 Go/No-Go (margin cụ thể do PE manager chốt trước khi test)
| Hạng mục | Go |
|---|---|
| PR trung bình | Non-inferior so với Ref (margin thỏa thuận) |
| Độ dốc PR/SR theo slurry life | Phẳng hơn Ref, có ý nghĩa thống kê (mục tiêu chính) |
| ExDO | Std không tăng; NG USL/LSL không tăng |
| OSA defect, Z-channel, NRD | Không tăng (non-inferior) |
| Ra/Rq, HMS Wq, MW/NW | Trong spec và non-inferior |
| Slurry | Không có kết tủa/nghẹt filter; pH refill không tăng |
| EHS/nước thải | Được phê duyệt |

---

# PART 11 — INDUSTRIAL FEASIBILITY ANALYSIS

| Hạng mục | Sulfonated polymer | Citric (opt.) | PC2506C | SHMP | Nonionic polymer |
|---|---|---|---|---|---|
| Chemical compatibility | Tương thích acid/Na2SO4 [SH]; kiểm tra với citrate/phosphate | Đã dùng | Đã dùng (N105Z) | Thủy phân ở pH thấp | Bridging nếu dose sai |
| Mixing system | Thêm 1 bước pha stock | Không đổi | Có sẵn quy trình | Hòa tan chậm, cần stock | Hòa tan polymer chậm (HEC) |
| Circulation | Có thể tạo bọt nhẹ [EV] | — | — | — | Tạo bọt/tăng viscosity [EV] |
| Filtration 0.1 µm | Polymer tan, rủi ro thấp–TB [EV] | — | [EV] | — | **Rủi ro** bám filter [SH] |
| Dosing | Dose theo mg/g SiO2; có thể cần bổ sung theo slurry life | Như hiện tại | Như N105Z | Cần bổ sung theo thời gian (thủy phân) | — |
| Slurry lifetime | Mục tiêu: kéo dài hoặc ổn định PR | Ổn định pH | ? | Hiệu lực giảm theo thời gian | — |
| Storage stability | Stock bền | Bền | Theo TDS | Stock thủy phân dần | Có thể phát triển vi sinh (polymer hữu cơ) |
| Wastewater | COD tăng; sulfonate khó phân hủy sinh học [SH] | COD | ? | **Phosphorus** (giới hạn xả thải) | COD |
| Handling safety | Thấp (theo SDS) | Thấp | Theo SDS | Thấp | Thấp |
| Cost | Mua mới + qualification | Thấp | Có sẵn | Thấp | Mua mới |
| Polishing / quality | [EV] | [EV] | [EV] | [EV] | [EV] |

Yêu cầu chung trước mass production:
- 4M change;
- EHS review (SDS, chemical compatibility chart, nước thải với bộ phận xử lý);
- incoming QC additive (CoA);
- SOP pha và bổ sung;
- SPC slurry (pH, conductivity, LPC).

---

# PART 12 — PRACTICAL IMPLEMENTATION ROADMAP

| Phase | Nội dung | Gate |
|---|---|---|
| 0. Information | TDS/SDS: SIH-18PH, DGS-G0901, PC2506C, Actos, EFFECT G-AD18-HY. Lấy kết quả đánh giá citric acid. Liên hệ supplier polymer sulfonate. Kiểm tra FTO patent L1 | Biết thành phần; có mẫu ứng viên mới |
| 1. Baseline slurry aging | ICP (Ba/Ca/Mg/Al/Na/Si), SO4²⁻, pH, conductivity, PSD/LPC, filterability theo slurry life #1→30 trên production (chỉ lấy mẫu). SEM/EDX pad clogging | Xác định cơ chế suy giảm chính: ion/kết tủa, aggregation hay debris |
| 2. MSA lab | Repeatability PSD/LPC, pH, conductivity, turbidity, viscosity | σ_measurement đã biết |
| 3. Lab screening | Part 8, giai đoạn 1 (dose-response) → giai đoạn 2 (factorial) | ≥ 1 ứng viên đạt acceptance §9.5 |
| 4. Mini polishing (nếu có máy test/1 MC) | 1 slurry life, so sánh với REF | Không có NG chất lượng; xu hướng PR theo slurry life tốt hơn |
| 5. Machine test | Part 10 (paired MC / crossover) | Go/No-Go §10.5 |
| 6. Implementation | 4M, EHS, SOP, SPC, roll-out 10 → 20 → 50 → 100% | Duy trì hiệu quả 1–2 tháng |

---

# PART 13 — TOP 5 IMMEDIATE ACTIONS

1. **Thu TDS/SDS/CoA:** SIH-18PH, DGS-G0901, PC2506C, Actos, EFFECT G-AD18-HY. Lấy kết quả đánh giá citric acid mới tại RS-F. ⇒ Phân loại lại Group 2; biết abrasive có stabilizer sẵn hay không.
2. **Đo slurry aging trên production** (#1, 5, 10, 15, 20, 25, 30): ICP Ba/Ca/Mg/Al/Na/Si, SO4²⁻, pH, conductivity, PSD + LPC, filterability. Ghép với PR/SR/ExDO cùng batch. ⇒ Xác định ion/kết tủa có tăng trước điểm gãy #20 hay không.
3. **Đọc `15. SEM&EDX.xlsx`; làm SEM/EDX pad clogging** (đầu và cuối slurry life; HPG1 so với GD7S). ⇒ Xác nhận hoặc bác bỏ giả thuyết BaSO4.
4. **Liên hệ supplier lấy mẫu polymer sulfonate** (NSF condensate, PSS, AA/AMPS, PVS) kèm TDS, Mw; song song đánh giá FTO patent US 9,053,736 với bộ phận IP.
5. **MSA cho phép đo slurry và chuẩn bị M2** (quy trình lấy và lưu slurry đã dùng); viết SOP lab mixing sequence (Part 8.5).

---

# PART 14 — REQUIRED INFORMATION FROM PROCESS ENGINEER

| # | Thông tin | Dùng cho |
|---|---|---|
| 1 | TDS/SDS/CoA của SIH-18PH, DGS-G0901 (D50, % solid, stabilizer, pH, ion tạp) | Nền slurry, compatibility |
| 2 | TDS/SDS PC2506C, Actos, EFFECT G-AD18-HY; lý do và dữ liệu áp dụng PC2506C cho N105Z | Group 2 |
| 3 | Công thức pha slurry chính xác theo item (HPG1, GD7S, N105Z…) và SOP mixing (thứ tự, thời gian, tốc độ khuấy) | REF, mixing sequence |
| 4 | Kết quả đánh giá citric acid mới (file Judgment 7–12 Sep, 10–12 Aug) | Rank 2 |
| 5 | Thành phần glass HPG1/GD7S (ít nhất là có/không: Ba, Ca, Mg, Al, B, Zn…) | Dự đoán ion leach |
| 6 | Thiết bị lab sẵn có: DLS, LPC (AccuSizer…), zeta, viscometer, turbidimeter, ICP, centrifuge | Part 8–9 |
| 7 | Dữ liệu slurry theo slurry life (nếu đã có): pH refill, conductivity, PSD | Baseline |
| 8 | Giới hạn xả thải (P, COD) và quy trình EHS phê duyệt hóa chất mới | Feasibility |
| 9 | Margin non-inferiority mà PE manager chấp nhận (PR, defect, ExDO) | Go/No-Go |
| 10 | Số MC có thể cấp cho test, lịch pad change | Part 10 |

---

# PART 15 — VERIFIED SCIENTIFIC REFERENCES

> "Đã xác minh" = tồn tại bản ghi DOI/patent/thư mục qua tra cứu web ngày 17-Dec-2026. Phần lớn **chưa đọc toàn văn**; nội dung trích từ abstract hoặc claim tóm tắt. Trường nào không xác minh được ghi rõ.

| ID | Trích dẫn | DOI / URL | Loại | Ghi chú xác minh |
|---|---|---|---|---|
| L1 | Uchino Y., Doi H., Nishimoto K. – *Method for manufacturing an aluminosilicate glass substrate for hard disks*, US 9,053,736 B2 | https://patents.google.com/patent/US9053736 | (A) patent | Assignee chưa xác nhận trong kết quả tra cứu; claim number cần đọc lại full text |
| L2 | HOYA – *Method for producing glass substrate for magnetic disk*, US 9,038,417 | https://patents.google.com/patent/US9038417 | (A) patent | Ví dụ H2SO4 0.15 mass%, pH ≤ 3, buffer tartaric/maleic: theo tóm tắt kết quả tra cứu; cần đọc full text |
| L3 | Kao – CN102863943B | https://patents.google.com/patent/CN102863943B/en | (A) patent | Chỉ có thông tin tóm tắt |
| L4 | *Particle size and surfactant effects on chemical mechanical polishing of glass using silica-based slurry*, Applied Optics 49(28), 2010 | https://www.osti.gov/biblio/22036536 | (A) | **Tác giả chưa xác minh** |
| L5 | Depasse J., Watillon A. – *The stability of amorphous colloidal silica*, J. Colloid Interface Sci. 33(3) (1970) 430–438 | 10.1016/0021-9797(70)90235-3 | (B) | DOI theo Scilit |
| L6 | Kobayashi M., Juillerat F., Galletto P., Bowen P., Borkovec M. – *Aggregation and charging of colloidal silica particles: effect of particle size*, Langmuir 21(13) (2005) 5761–5769 | 10.1021/la046829z | (B) | Xác minh qua PubMed/Unige |
| L7 | Metin C.O., Lake L.W., Miranda C.R., Nguyen Q.P. – *Stability of aqueous silica nanoparticle dispersions*, J. Nanopart. Res. 13 (2011) 839–850 | 10.1007/s11051-010-0085-1 | (B) | Năm ghi 2010/2011 tùy nguồn |
| L8 | Trompette J.L., Meireles M. – *Ion-specific effect on the gelation kinetics of concentrated colloidal silica suspensions*, J. Colloid Interface Sci. 263 (2003) 522–527 | DOI chưa xác minh | (B) | Trích theo reference list của L9 |
| L9 | van der Linden M., Conchúir B.O., et al. – *Microscopic origin of the Hofmeister effect in gelation kinetics of colloidal silica*, J. Phys. Chem. Lett. (2015) | https://arxiv.org/abs/1508.07020 | (B) | Volume/pages chưa xác minh |
| L10 | Rubio J., Kitchener J.A. – *The mechanism of adsorption of poly(ethylene oxide) flocculant on silica*, J. Colloid Interface Sci. 57(1) (1976) 132–141 | DOI chưa xác minh | (B) | Trích theo reference list |
| L11 | Kawasaki S., Kobayashi M. – PEO + silica nanoparticle (Colloids Surf. A) | 10.1016/j.colsurfa.2017.10.033 | (B) | Tiêu đề chính xác cần kiểm tra |
| L12 | Hommel H. et al. – *Adsorption properties of silica towards poly(ethylene oxide) as a function of pH studied by spin-labelling*, Z. Phys. Chem. 215 (2001) 593 | 10.1524/zpch.2001.215.5.593 | (B) | Danh sách tác giả cần kiểm tra |
| L13 | PMAA adsorption on functionalized silica nanoparticles (HAL) | https://hal.archives-ouvertes.fr/hal-03576299 | (B) | Tác giả/journal chưa xác minh |
| L14 | Choi W., Lee S.-M., Abiade J., Singh R.K. – *Effect of slurry ionic salts at dielectric silica CMP*, J. Electrochem. Soc. 151(3) (2004) G185 | DOI chưa xác minh (ECS) | (C) | Theo reference list |
| L15 | *Influence of ionic strength and pH-value on the silicon dioxide polishing behaviour of slurries based on pure silica suspensions*, MRS Online Proc. | https://www.cambridge.org/core/journals/mrs-online-proceedings-library-archive/article/influence-of-ionic-strength-and-phvalue-on-the-silicon-dioxide-polishing-behaviour-of-slurries-based-on-pure-silica-suspensions/7F4640A8ED1219F5AF0AE7B249987209 | (C) | Tác giả/năm chưa đọc |
| L16 | Amjad Z. – *Inhibition of barium sulfate precipitation: effects of additives, solution pH, and supersaturation*, Water Treatment 9 (1994) 47–56 | https://lubrizol.com/-/media/Lubrizol/Water-Treatment/Documents/Carbosperse-Library/Inhibition-of-Barium-Sulfate-Precipitation--Effects-of-Additives-Solution-pH-and-Supersaturation.pdf | (D) | — |
| L16b | *Inhibition of barium sulfate deposition by polycarboxylates of various molecular structures*, SPE Production Engineering | https://www.osti.gov/biblio/7017312 | (D) | Tác giả chưa xác minh |
| L17 | US 4,710,303 – *Low molecular weight polyvinyl sulfonate for low pH barium sulfate scale control* | https://patents.google.com/patent/US4710303 | (D) patent | — |
| L18 | US 5,486,294 – *Method of inhibiting barium sulfate and strontium sulfate scale at low pH* | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5486294 | (D) patent | — |
| L19 | Iler R.K. – *The Chemistry of Silica*, Wiley, 1979, ISBN 978-0-471-02404-0 | https://search.worldcat.org/oclc/4492856 | (B) sách | Các giá trị pH ổn định cần đối chiếu trang cụ thể |
| L20 | US 8,821,215 B2 – *Polypyrrolidone polishing composition and method* | https://patents.google.com/patent/US8821215 | (C) patent | Khoảng PVP 0.005–0.8 wt% và cảnh báo kết tủa đến từ một patent khác trong cùng kết quả tra cứu → cần xác định đúng số patent |

Tài liệu CeO2 (Cook 1990, Hoshino 2001…) trong `A_Additive_Slurry_FP.md` **không được dùng** cho Session 1 theo yêu cầu phạm vi.

---

# KẾT THÚC SESSION 1

### 1. Recommended Additive Shortlist
1. **Sulfonated anionic polymer** (NSF condensate / PSS / AA-AMPS / PVS) — mới.
2. **Citric acid optimization** — có sẵn (reference + buffer/chelant).
3. **PC2506C** — có sẵn, gate TDS.
4. **SHMP** — có sẵn, gate ICP (ion đa hóa trị) + đo thủy phân.
5. **Nonionic polymer Mw thấp** (PEG/PVP/HEC) — mới, cho mục tiêu defect/scratch.

**Loại (có lý do):** H2O2, ascorbic/erythorbic acid, KOH, IPA, CEOLUS RC-591, fluorosilicic acid, EDTA (ở pH 2–3). Không phải additive: SIH-18PH, SHOROX A-10, LUMINOX TE-98, FO#1000, A#800.

### 2. Scientific Justification
- Ở pH 2–4, silica gần IEP; ổn định dựa trên hydration (L5). Cation đa hóa trị phá ổn định mạnh (L7).
- Polycarboxylate không ion hóa → có thể bridging (L10, L13). Chỉ nhóm **−SO3⁻** cho điện tích thật ở pH này. Đây cũng là nhóm có bằng chứng (A) cho silica + aluminosilicate glass ở pH acid (L1), và có bằng chứng ức chế BaSO4 ở pH < 4 (L17).
- Buffer hữu cơ giữ pH theo thời gian polishing (L2), phù hợp vấn đề suy giảm theo slurry life.
- Mức bằng chứng: **[SH]** cho tất cả. Chưa có [CF] tại HOYA FP.

### 3. Lab Screening Plan
- Matrix M1 (tươi) + M2 (slurry đã dùng #20–30).
- Controls REF, REF-pH, REF-IS.
- Dose theo D_sat (adsorption titration) hoặc theo tỷ lệ mol với ion ICP.
- Đo 0–48 h: pH, conductivity, DLS + **LPC**, turbidity, viscosity, zeta, filterability 0.1 µm.
- ≥ 3 lần pha độc lập; mixed model + Dunnett + TOST.

### 4. Expected Technical Risks
| Rủi ro | Ứng viên liên quan | Kiểm soát |
|---|---|---|
| RR giảm do hấp phụ lên glass | Sulfonate, nonionic | Dose thấp nhất đạt yêu cầu; đo adsorption lên glass |
| Bridging / depletion flocculation | Nonionic, polymer Mw cao, sulfonate dư | Quét dose rộng; LPC |
| False stability (viscosity) | Polymer, RC-591 | Viscosity + PSD đồng thời |
| Thủy phân, mất tác dụng theo thời gian | SHMP | Đo ortho-P, bổ sung theo thời gian |
| Defect/residue mới | Tất cả | OSA, NRD, SEM/EDX |
| Nghẹt filter 0.1 µm | Polymer | Filterability test |
| Nước thải P/COD | SHMP, phosphonate, polymer | EHS review |
| IP/FTO | Sulfonate (L1) | Kiểm tra với IP |
| Giả thuyết Ba/BaSO4 sai | Sequestrant/inhibitor | Phase 1 (ICP, SEM/EDX) trước khi đầu tư screening |

### 5. Immediate Next Actions
Xem Part 13: (1) TDS/SDS; (2) slurry aging + ICP trên production; (3) SEM/EDX pad clogging; (4) mẫu polymer sulfonate + FTO; (5) MSA + SOP lab.

---

**SESSION 1 v1 COMPLETED — xem báo cáo cuối `S1_Final_HPG1_Additive_Report.md`.**
(Session 2 chạy riêng.)
