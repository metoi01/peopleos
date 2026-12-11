# Teslim e-postası şablonu / Submission e-mail template

CS411 Project #2 (PeopleOS). Bu dosya bir şablondur: gönderilmiş bir e-posta değildir. `[...]` ile işaretli yerleri ekip doldurur. E-posta adresleri ve Section TA adresi bu depoda yoktur; uydurulmadı.

This file is a template, not a sent e-mail. The team fills every place marked `[...]`. This repository holds no e-mail address of any member and no Section TA address, so none was invented.

## Son tarihler / Deadlines

| Ne / What | Son tarih / Due |
|---|---|
| Rapor (PDF) ve kod bağlantısı / Report (PDF) and code link | 11 Aralık 2026, 23:59 / 11 Dec 2026, 23:59 |
| Sunum slaytı / Presentation slides | 12 Aralık 2026, 23:59 / 12 Dec 2026, 23:59 |

## Alıcılar / Recipients

- altunel@bilkent.edu.tr
- [Section TA adresi: ekip doldurur] / [Section TA address: the team fills this in]

## Konu / Subject

```
CS411 p#2 submission - [Ad][Soyad]
```

`[Ad][Soyad]` = e-postayı gönderen üyenin adı ve soyadı. / The first and last name of the member who sends the e-mail.

## Gövde / Body

```
Dear Instructor and TA,

We submit Project #2 (PeopleOS) of CS411. The team:

Mert Okhan İbrahimağaoğlu - [e-posta yazın] - 22201699
Hüseyin Deniz Kurtulan - [e-posta yazın] - 22203720
Burakhan Kaldırım - [e-posta yazın] - 22201808
Ferit Bilgi - [e-posta yazın] - 22102554

Attached: the report (CS411_Project2_Report.pdf). The code is in the
repository: https://github.com/metoi01/peopleos
The README.md is at the root of the repository. It explains how to run
the system and where the tests are. (The code zip is over 20 MB, so it is
not attached.)

[Only if the team decides to send a zip instead: attach
CS411_Project2_Code_peopleos.zip, with README.md at the root of the folder
peopleos/, and remove the repository sentences above.]

The presentation slides follow by 12 December 23:59.

Best regards,
[Ad] [Soyad]
```

Türkçe karşılığı (isteğe bağlı) / Turkish version (optional):

```
Sayın Hocam ve Asistan,

CS411 Project #2 (PeopleOS) teslimimiz ekte. Ekip:

Mert Okhan İbrahimağaoğlu - [e-posta yazın] - 22201699
Hüseyin Deniz Kurtulan - [e-posta yazın] - 22203720
Burakhan Kaldırım - [e-posta yazın] - 22201808
Ferit Bilgi - [e-posta yazın] - 22102554

Ek: rapor (CS411_Project2_Report.pdf). Kod depoda: https://github.com/metoi01/peopleos
README.md deponun kökündedir; çalıştırma ve test yerlerini anlatır.
(Kod zip'i 20 MB'ı geçtiği için eklenmedi.)

Sunum slaytı 12 Aralık 23:59'a kadar gönderilecektir.

Saygılarımla,
[Ad] [Soyad]
```

Ad ve öğrenci numaraları `docs/report/main.tex` kapağından alındı. Numaraların doğruluğunu ekip teyit eder; bu depo kanıtlayamaz. / Names and student numbers come from the cover of `docs/report/main.tex`. The team confirms that the numbers are right; this repository cannot prove them.

## Ekler / Attachments

| Dosya / File | Not |
|---|---|
| `CS411_Project2_Report.pdf` | Yalnızca PDF. Başka rapor biçimi eklenmez. / PDF only. No other report format. |
| Depo bağlantısı / Repository link (birincil / primary) | https://github.com/metoi01/peopleos. Kod zip'i 20 MB'ı geçtiği için kod e-postaya eklenmez; ek yalnızca rapor PDF'idir. Hocanın açamadığı bir bağlantı geçerli teslim sayılmaz: göndermeden önce depo görünürlüğü kontrol edilir (bkz. PROJECT_STATUS.md, Pending 3). / The code zip is over 20 MB, so the code is not attached; the only attachment is the report PDF. A link the instructor cannot open is no delivery: check the repository visibility before sending (see PROJECT_STATUS.md, Pending 3). |
| (yedek / fallback) `CS411_Project2_Code_peopleos.zip` | Yalnızca zip 20 MB'ın altına inerse ya da depo hocaya açılamazsa. `.env`, `.git`, `node_modules`, `.venv` ve veri tabanı dosyaları girmez; `peopleos/README.md` kökte olmalı. / Only if the zip gets under 20 MB or the repository cannot be opened by the instructor. No `.env`, `.git`, `node_modules`, `.venv` or database files; `peopleos/README.md` at the root. |

## Göndermeden önce kontrol listesi / Checklist before sending

- [ ] Konu tam olarak `CS411 p#2 submission - [Ad][Soyad]` biçiminde ve gönderenin adı yazılı. / Subject has the exact form and the sender's name.
- [ ] Alıcılarda `altunel@bilkent.edu.tr` ve Section TA adresi var. Section TA adresi ekipçe dolduruldu. / Both recipients are there; the Section TA address is filled in.
- [ ] Dört üyenin hepsi gövdede: ad, soyad, e-posta, öğrenci numarası. Köşeli parantez kalmadı. / All four members are in the body with name, e-mail and student number. No bracket is left.
- [ ] Öğrenci numaraları ekipçe teyit edildi. / The team confirmed the student numbers.
- [ ] Rapor PDF'i `CS411_Project2_Report.pdf` adıyla ekte, yalnızca PDF. Sayfa sınırı aşılmadı (kapak dahil 30 sayfa). / Report PDF attached under that name, PDF only, page limit kept (30 pages including the cover).
- [ ] Rapor PDF'i son sürüm: kapak tarihi, sayılar (tablo, işlem, port) ve kapsam metni güncel. / Report PDF is the latest version: cover date, counts and scope text are current.
- [ ] Son commit https://github.com/metoi01/peopleos deposuna itildi; belgeler son hâlinde (README, PROJECT_STATUS, TEST_REPORT). / The latest commit is pushed to the repository with the final documents.
- [ ] Depo hocaya açık (görünürlük kontrol edildi); `.env` ve gerçek sır depoda yok. / The repository is open to the instructor (visibility checked); no `.env` or real secret in it.
- [ ] Ek yalnızca rapor PDF'i; kod zip'i eklenmedi (20 MB'ı geçiyor). / The only attachment is the report PDF; no code zip (over 20 MB).
- [ ] Son tarih: rapor ve kod 11 Aralık 23:59. / Deadline: report and code 11 Dec 23:59.
- [ ] Slayt (`docs/presentation/slides.pdf`) 12 Aralık 23:59'a kadar ayrıca gönderilecek; sayılar raporla aynı. / Slides are sent separately by 12 Dec 23:59; the numbers match the report.
- [ ] Gönderilen e-postanın bir kopyası ekipte saklandı. / The team keeps a copy of the sent e-mail.
