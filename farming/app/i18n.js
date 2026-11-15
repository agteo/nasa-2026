// Interface text for Field of View.
// English is the source. Thai, Bahasa Indonesia and Bahasa Melayu are DRAFT AI TRANSLATIONS (Claude) and must be
// reviewed by native speakers before real use — especially the questions, risk lines and disclaimer.
// Region-specific text (questions, places, options) only needs English + that region's own language;
// anything missing falls back to English.
// Placeholders: {name}. Keep sentences short (about 12 words) and plain.

window.I18N = {
  en: {
    _name: "English", _draft: false,
    demo_badge: "Sample plan", demo_note: "This is an example for a rice farmer in Chum Saeng, Nakhon Sawan, who burns straw, has some irrigation, and wants no smoke, less fertiliser to buy and money soon. Make one for your own farm in about three minutes.", demo_cta: "Make a plan for my farm",
    map_credit: "Background: Sentinel-2 cloudless 2016 by EOX (contains modified Copernicus Sentinel data), CC BY 4.0.",
    already_doing: "You already do something like this", baseline_noburn: "{crop} as you grow it now, without burning", baseline_noburn_note: "You told us you don't burn crop waste. That is already the most important step; the ideas below may add more.", what_common: "Common practice here", compare_common: "Compared with common practice here", change_intro_none: "None of these options beats what you do now on the goals you chose. This is the easiest no-burn change to consider.", note_rainfed_one_crop: "Without irrigation, most farms here grow one rice crop a year. The calendar assumes two, so check the comparison with your officer.",
    assume_note: "The crop calendar and district locations are estimates that need local checking. Rain and soil wetness come from one NASA POWER point, averaged {y1}–{y2}.",
    map_caption: "Fires on farmland and scrub seen from space, {years} (NASA VIIRS; forest fires not shown). Bigger dot = more fires. Ring = 10 km around your place.", map_hint: "Tap a place to choose it.",
    hero_eyebrow: "NASA satellite data for your farm", hero_title: "Plan next season without burning", hero_body: "See what satellites saw on farms near you, and get one practical change to try.", nav_place: "Place", nav_farm: "Farm", nav_goals: "Goals", nav_plan: "Plan", draft_short: "", plan_for: "Your plan for {place}",
    tagline: "See what your field does through the year, and one change you could try.",
    language: "Language",
    privacy: "Your answers stay on this phone.",
    draft_note: "",
    step: "Step {n} of {total}",
    next: "Next", back: "Back", see_results: "See my plan", start_over: "Start again", change_answers: "Change answers",
    place_title: "Where is your farm?",
    place_hint: "Choose your area, then the nearest town or district.",
    area: "Area", nearest_place: "Nearest town or district",
    use_location: "Use my location",
    location_failed: "Could not get your location. Please choose from the list.",
    location_outside: "You seem to be outside the areas this tool covers. Please choose from the list.",
    location_found: "Nearest place found: {place}",
    farm_title: "About your farm",
    farm_hint: "Choose the answer that fits best.",
    goals_title: "What matters most to you?",
    goals_hint: "Choose up to 3.",
    goals: { no_burn: "No smoke", soil_n: "Less fertiliser to buy", cover: "Keep soil from washing away",
             low_risk: "Safe to try", quick_income: "Money soon", forage: "Feed for animals" },
    year_title: "Your year now",
    row_rain: "Rain", row_fire: "Farm fire seen from space", row_field: "Your field",
    rain_key: "Bigger drop = more rain",
    fire_key: "Bigger dot = more fire seen in that month, on average",
    fire_sentence: "Fire on farmland or scrub was seen within {km} km of {place} in {month} in {n} of the last {total} years.",
    fire_last: "Last seen: {date}.",
    fire_none: "No fire on farmland or scrub was seen within {km} km of {place} in {years}.",
    fire_missing: "Satellite fire data for this area is not loaded yet.",
    sat_limits: "Only fires on farmland, scrub or swamp land are counted; forest fires are left out. The satellite passes about twice a day, misses small fires and cannot tell whose fire it is.",
    dry_usual: "Usually dry (under {mm} mm of rain): {months}.",
    dry_none: "In a normal year it rains every month.",
    dry_year: "In dry years ({years}) it is also dry in: {months}.",
    heavy_rain: "About {n} days a year of very heavy rain. On steep bare land this washes soil away.",
    change_title: "One change to try next season",
    change_intro_best: "This change fits what you chose best.",
    change_intro_baseline: "What you do now already does well on what you chose. If you want to stop burning, this is the easiest change to try.",
    now: "Now", with_change: "With this change",
    compare_title: "Compared with what you do now",
    better: "Better", same: "Same", worse: "Worse",
    when_start: "When to start", you_need: "What you need", work: "Work", could_go_wrong: "What could go wrong",
    ask_officer: "Ask your agriculture officer", try_small: "Try it on a small part of your field first.",
    why_people: "Why people do it now", what_now: "What you do now",
    other_title: "Other ideas", long_term: "Takes 3+ years. Needs a group or a programme.",
    not_for_you: "Probably not for your field",
    disclaimer: "These are ideas from satellite data and general crop knowledge. You know your field best. Talk to your agriculture officer before you change anything.",
    share: "Share", print: "Print or save as PDF", copied: "Link copied",
    share_text: "My field plan: {title}",
    officer_notes: "Notes from the agriculture officer:",
    data_page: "For officers and judges: see the satellite data",
    footer_data: "Data: NASA FIRMS (fires seen by satellite) and NASA POWER (rain, temperature, soil wetness).",
    footer_ai: "Crop options, translations and code were drafted with AI (Claude). They have not yet been checked by agronomists or native speakers.",
    cat: { main: "{crop} growing", relay: "Beans sown into the {crop}", legume: "Beans", crop: "Second crop",
           perennial: "Trees or year-round crop", mulch: "Stalks or straw left on the ground", bare: "Bare soil", burn: "Burning time", fish: "Fish or ducks" },
    crops: { maize: "maize", rice: "rice", rice_bean: "rice bean", mung_bean: "mung bean", pigeon_pea: "pigeon pea",
             mucuna: "velvet bean", coffee: "coffee", peanut: "groundnut", pineapple: "pineapple", jelutung: "jelutung", sweet_corn: "sweet corn", vegetables: "vegetables", liberica: "Liberica coffee", purun: "purun", gliricidia: "gliricidia", cashew: "cashew" },
    r: {
      burns: "Uses fire", no_fire: "No fire needed",
      legume: "Nitrogen from {crops} feeds the soil", straw_returned: "Straw goes back into the soil", no_legume: "Nothing extra feeds the soil",
      crop_cover: "{crop} covers the ground", mulch_cover: "Stalks or straw cover the ground", bare: "Ground is bare in the dry months",
      nothing_new: "Nothing new that can fail",
      fits: "{crop} has enough water even in a dry year",
      fits_normal_not_dry: "{crop} has enough water in a normal year, but not in a dry year",
      too_long: "{crop} needs more rain than there is after harvest",
      long_season: "{crop} takes time to grow; young plants are at risk",
      extra_income: "Straw or stalks earn money or feed animals", years_to_income: "Years before the first income",
      over_a_year: "More than a year to the first harvest", same_income: "Same income as now", second_crop: "A second crop to sell or eat", replaces_crop: "Replaces your second rice crop, so income depends on its price compared with rice",
      forage: "Gives animal feed", little_forage: "Little animal feed",
      waterlogged: "Not for fields where water often stands", deep_peat: "Not for deep peat",
      check_peat_depth: "Check how deep your peat is first", no_drainage: "Not for fields that stay wet between seasons",
    },
  },

  th: {
    _name: "ไทย", _draft: true,
    demo_badge: "แผนตัวอย่าง", demo_note: "นี่คือตัวอย่างสำหรับชาวนาในอำเภอชุมแสง จังหวัดนครสวรรค์ ที่เผาฟาง มีน้ำชลประทานบ้าง และอยากให้ไม่มีควัน ซื้อปุ๋ยน้อยลง และมีรายได้เร็ว ทำแผนสำหรับแปลงของคุณเองได้ในประมาณ 3 นาที", demo_cta: "ทำแผนสำหรับแปลงของฉัน",
    map_credit: "ภาพพื้นหลัง: Sentinel-2 cloudless 2016 โดย EOX (ดัดแปลงจากข้อมูล Copernicus Sentinel) CC BY 4.0",
    already_doing: "คุณทำคล้ายแบบนี้อยู่แล้ว", baseline_noburn: "ปลูก{crop}แบบที่ทำอยู่ โดยไม่เผา", baseline_noburn_note: "คุณบอกว่าไม่เผาเศษพืช นั่นเป็นก้าวที่สำคัญที่สุดแล้ว ทางเลือกด้านล่างอาจช่วยเพิ่มประโยชน์ได้อีก", what_common: "วิธีที่นิยมในพื้นที่", compare_common: "เทียบกับวิธีที่นิยมในพื้นที่", change_intro_none: "ไม่มีทางเลือกใดดีกว่าวิธีที่คุณทำอยู่ตามเป้าหมายที่เลือก นี่คือการเปลี่ยนแบบไม่เผาที่ลองได้ง่ายที่สุด", note_rainfed_one_crop: "หากไม่มีน้ำชลประทาน แปลงส่วนใหญ่ที่นี่ทำนาปีละครั้ง ปฏิทินนี้สมมติว่าทำ 2 ครั้ง ควรตรวจการเปรียบเทียบกับเจ้าหน้าที่",
    assume_note: "ปฏิทินการปลูกและตำแหน่งอำเภอเป็นค่าประมาณที่ต้องตรวจสอบในพื้นที่ ข้อมูลฝนและความชื้นดินมาจากจุด NASA POWER จุดเดียว เฉลี่ยปี {y1}–{y2}",
    map_caption: "ไฟบนพื้นที่เกษตรและป่าละเมาะที่ดาวเทียมเห็น {years} (NASA VIIRS ไม่แสดงไฟป่า) จุดใหญ่ = ไฟมาก วงกลม = รัศมี 10 กม. รอบพื้นที่ของคุณ", map_hint: "แตะชื่อพื้นที่เพื่อเลือก",
    hero_eyebrow: "ข้อมูลดาวเทียม NASA สำหรับแปลงของคุณ", hero_title: "วางแผนฤดูหน้าโดยไม่ต้องเผา", hero_body: "ดูว่าดาวเทียมเห็นอะไรในแปลงใกล้บ้านคุณ และรับข้อเสนอหนึ่งข้อที่ลองทำได้จริง", nav_place: "พื้นที่", nav_farm: "แปลง", nav_goals: "เป้าหมาย", nav_plan: "แผน", draft_short: "คำแปลฉบับร่าง", plan_for: "แผนสำหรับ{place}",
    tagline: "ดูว่าแปลงของคุณเป็นอย่างไรตลอดปี และสิ่งหนึ่งที่ลองเปลี่ยนได้",
    language: "ภาษา",
    privacy: "คำตอบของคุณเก็บไว้ในโทรศัพท์เครื่องนี้เท่านั้น",
    draft_note: "คำแปลฉบับร่าง ยังไม่ได้ตรวจโดยเจ้าของภาษา",
    step: "ขั้นที่ {n} จาก {total}",
    next: "ถัดไป", back: "ย้อนกลับ", see_results: "ดูแผนของฉัน", start_over: "เริ่มใหม่", change_answers: "แก้คำตอบ",
    place_title: "แปลงของคุณอยู่ที่ไหน",
    place_hint: "เลือกพื้นที่ แล้วเลือกอำเภอหรือเมืองที่ใกล้ที่สุด",
    area: "พื้นที่", nearest_place: "อำเภอหรือเมืองที่ใกล้ที่สุด",
    use_location: "ใช้ตำแหน่งของฉัน",
    location_failed: "หาตำแหน่งไม่ได้ กรุณาเลือกจากรายการ",
    location_outside: "ดูเหมือนคุณอยู่นอกพื้นที่ที่เครื่องมือนี้ครอบคลุม กรุณาเลือกจากรายการ",
    location_found: "ที่ใกล้ที่สุด: {place}",
    farm_title: "เกี่ยวกับแปลงของคุณ",
    farm_hint: "เลือกคำตอบที่ตรงที่สุด",
    goals_title: "อะไรสำคัญที่สุดสำหรับคุณ",
    goals_hint: "เลือกได้ไม่เกิน 3 ข้อ",
    goals: { no_burn: "ไม่มีควัน", soil_n: "ซื้อปุ๋ยน้อยลง", cover: "กันดินถูกชะล้าง",
             low_risk: "ลองได้โดยเสี่ยงน้อย", quick_income: "มีรายได้เร็ว", forage: "มีอาหารสัตว์" },
    year_title: "หนึ่งปีของแปลงคุณตอนนี้",
    row_rain: "ฝน", row_fire: "ไฟในพื้นที่เกษตรจากดาวเทียม", row_field: "แปลงของคุณ",
    rain_key: "หยดใหญ่ = ฝนมาก",
    fire_key: "จุดใหญ่ = พบไฟในเดือนนั้นมากกว่า โดยเฉลี่ย",
    fire_sentence: "พบไฟบนพื้นที่เกษตรหรือป่าละเมาะในรัศมี {km} กม. จาก{place} ในเดือน{month} {n} ปี จาก {total} ปีที่ผ่านมา",
    fire_last: "พบล่าสุด: {date}",
    fire_none: "ไม่พบไฟบนพื้นที่เกษตรหรือป่าละเมาะในรัศมี {km} กม. จาก{place} ในช่วง {years}",
    fire_missing: "ยังไม่ได้โหลดข้อมูลไฟจากดาวเทียมของพื้นที่นี้",
    sat_limits: "นับเฉพาะไฟบนพื้นที่เกษตร ป่าละเมาะ หรือพื้นที่ชุ่มน้ำ ไม่นับไฟป่า ดาวเทียมผ่านประมาณวันละ 2 ครั้ง อาจไม่เห็นไฟขนาดเล็ก และบอกไม่ได้ว่าเป็นไฟของใคร",
    dry_usual: "ปกติแล้ง (ฝนน้อยกว่า {mm} มม.): {months}",
    dry_none: "ปีปกติมีฝนทุกเดือน",
    dry_year: "ในปีแล้ง ({years}) จะแล้งเพิ่มในเดือน: {months}",
    heavy_rain: "มีฝนตกหนักมากประมาณ {n} วันต่อปี บนที่ลาดชันที่ดินโล่ง ฝนจะชะหน้าดินไป",
    change_title: "สิ่งหนึ่งที่ลองเปลี่ยนได้ในฤดูหน้า",
    change_intro_best: "ทางเลือกนี้ตรงกับสิ่งที่คุณเลือกมากที่สุด",
    change_intro_baseline: "วิธีที่ทำอยู่ตอนนี้ก็ตอบสิ่งที่คุณเลือกได้ดี ถ้าอยากเลิกเผา นี่คือทางเลือกที่ลองได้ง่ายที่สุด",
    now: "ตอนนี้", with_change: "ถ้าเปลี่ยน",
    compare_title: "เทียบกับวิธีที่ทำอยู่",
    better: "ดีกว่า", same: "เท่าเดิม", worse: "แย่กว่า",
    when_start: "เริ่มเมื่อไร", you_need: "สิ่งที่ต้องมี", work: "แรงงาน", could_go_wrong: "อาจมีปัญหาอะไร",
    ask_officer: "ถามเกษตรตำบล", try_small: "ลองในพื้นที่เล็กๆ ของแปลงก่อน",
    why_people: "ทำไมจึงทำแบบนี้", what_now: "วิธีที่ทำอยู่ตอนนี้",
    other_title: "ทางเลือกอื่น", long_term: "ใช้เวลา 3 ปีขึ้นไป ต้องทำร่วมกับกลุ่มหรือโครงการ",
    not_for_you: "อาจไม่เหมาะกับแปลงของคุณ",
    disclaimer: "นี่เป็นเพียงแนวคิดจากข้อมูลดาวเทียมและความรู้ทั่วไปเรื่องพืช คุณรู้จักแปลงของคุณดีที่สุด ควรปรึกษาเกษตรตำบลก่อนเปลี่ยนแปลง",
    share: "แชร์", print: "พิมพ์หรือบันทึกเป็น PDF", copied: "คัดลอกลิงก์แล้ว",
    share_text: "แผนแปลงของฉัน: {title}",
    officer_notes: "บันทึกจากเกษตรตำบล:",
    data_page: "สำหรับเจ้าหน้าที่และกรรมการ: ดูข้อมูลดาวเทียม",
    footer_data: "ข้อมูล: NASA FIRMS (จุดความร้อนจากดาวเทียม) และ NASA POWER (ฝน อุณหภูมิ ความชื้นดิน)",
    footer_ai: "ทางเลือกการปลูก คำแปล และโค้ด ร่างด้วย AI (Claude) ยังไม่ได้ตรวจโดยนักวิชาการเกษตรหรือเจ้าของภาษา",
    cat: { main: "ปลูก{crop}", relay: "หยอดถั่วแซมใน{crop}", legume: "ถั่ว", crop: "พืชรอบสอง",
           perennial: "ไม้ยืนต้นหรือพืชตลอดปี", mulch: "ตอซังคลุมดิน", bare: "ดินโล่ง", burn: "ช่วงเผา", fish: "ปลาหรือเป็ด" },
    crops: { maize: "ข้าวโพดเลี้ยงสัตว์", rice: "ข้าว", rice_bean: "ถั่วนิ้วนางแดง", mung_bean: "ถั่วเขียว", pigeon_pea: "ถั่วมะแฮะ",
             mucuna: "ถั่วเวลเวท", coffee: "กาแฟ", peanut: "ถั่วลิสง", pineapple: "สับปะรด", jelutung: "เจลูตง", sweet_corn: "ข้าวโพดหวาน", vegetables: "ผัก", liberica: "กาแฟลิเบอริกา", purun: "ต้นปูรุน", gliricidia: "แคฝรั่ง", cashew: "มะม่วงหิมพานต์" },
    r: {
      burns: "มีการเผา", no_fire: "ไม่ต้องเผา",
      legume: "{crops}ช่วยบำรุงดิน", straw_returned: "ฟางกลับคืนสู่ดิน", no_legume: "ไม่มีพืชช่วยบำรุงดิน",
      crop_cover: "{crop}คลุมดิน", mulch_cover: "ตอซังหรือฟางคลุมดิน", bare: "ดินโล่งในหน้าแล้ง",
      nothing_new: "ไม่มีอะไรใหม่ที่อาจล้มเหลว",
      fits: "{crop}ได้น้ำพอแม้ในปีแล้ง",
      fits_normal_not_dry: "{crop}ได้น้ำพอในปีปกติ แต่ไม่พอในปีแล้ง",
      too_long: "{crop}ต้องการน้ำฝนมากกว่าที่มีหลังเก็บเกี่ยว",
      long_season: "{crop}ใช้เวลาโต ต้นอ่อนเสี่ยงตาย",
      extra_income: "ฟางหรือต้นพืชขายได้หรือใช้เลี้ยงสัตว์", years_to_income: "หลายปีกว่าจะมีรายได้",
      over_a_year: "มากกว่าหนึ่งปีกว่าจะเก็บเกี่ยวครั้งแรก", same_income: "รายได้เท่าเดิม", second_crop: "มีพืชรอบสองไว้ขายหรือกิน", replaces_crop: "ใช้แทนข้าวรอบสอง รายได้จึงขึ้นกับราคาเทียบกับข้าว",
      forage: "ได้อาหารสัตว์", little_forage: "ได้อาหารสัตว์น้อย",
      waterlogged: "ไม่เหมาะกับแปลงที่น้ำขังบ่อย", deep_peat: "ไม่เหมาะกับพรุลึก",
      check_peat_depth: "ตรวจความลึกของดินพรุก่อน", no_drainage: "ไม่เหมาะกับแปลงที่เปียกตลอดระหว่างฤดู",
    },
  },

  id: {
    _name: "Bahasa Indonesia", _draft: true,
    demo_badge: "Contoh rencana", demo_note: "Ini contoh untuk petani padi di Chum Saeng, Nakhon Sawan, yang membakar jerami, punya sedikit irigasi, dan ingin tanpa asap, hemat pupuk, dan cepat menghasilkan. Buat rencana untuk lahan Anda sendiri dalam sekitar tiga menit.", demo_cta: "Buat rencana untuk lahan saya",
    map_credit: "Latar: Sentinel-2 cloudless 2016 oleh EOX (berisi data Copernicus Sentinel yang dimodifikasi), CC BY 4.0.",
    already_doing: "Anda sudah melakukan hal serupa", baseline_noburn: "{crop} seperti yang Anda tanam sekarang, tanpa membakar", baseline_noburn_note: "Anda mengatakan tidak membakar sisa tanaman. Itu sudah langkah terpenting; pilihan di bawah mungkin menambah manfaat.", what_common: "Cara yang umum di sini", compare_common: "Dibandingkan cara yang umum di sini", change_intro_none: "Tidak ada pilihan yang lebih baik daripada cara Anda sekarang untuk tujuan yang Anda pilih. Ini perubahan tanpa bakar yang paling mudah dipertimbangkan.", note_rainfed_one_crop: "Tanpa irigasi, kebanyakan sawah di sini hanya ditanami padi sekali setahun. Kalender ini menganggap dua kali, jadi periksa perbandingannya dengan penyuluh.",
    assume_note: "Kalender tanam dan lokasi kecamatan adalah perkiraan yang perlu dicek di lapangan. Data hujan dan kelembapan tanah dari satu titik NASA POWER, rata-rata {y1}–{y2}.",
    map_caption: "Api di lahan pertanian dan semak dari satelit, {years} (NASA VIIRS; kebakaran hutan tidak ditampilkan). Titik lebih besar = lebih banyak api. Lingkaran = 10 km di sekitar lokasi Anda.", map_hint: "Ketuk nama tempat untuk memilih.",
    hero_eyebrow: "Data satelit NASA untuk lahan Anda", hero_title: "Rencanakan musim depan tanpa membakar", hero_body: "Lihat apa yang terlihat satelit di lahan dekat Anda, dan dapatkan satu perubahan yang bisa dicoba.", nav_place: "Lokasi", nav_farm: "Lahan", nav_goals: "Tujuan", nav_plan: "Rencana", draft_short: "Terjemahan draf", plan_for: "Rencana untuk {place}",
    tagline: "Lihat keadaan lahan Anda sepanjang tahun, dan satu perubahan yang bisa dicoba.",
    language: "Bahasa",
    privacy: "Jawaban Anda hanya tersimpan di HP ini.",
    draft_note: "Terjemahan draf — belum diperiksa penutur asli.",
    step: "Langkah {n} dari {total}",
    next: "Lanjut", back: "Kembali", see_results: "Lihat rencana saya", start_over: "Mulai lagi", change_answers: "Ubah jawaban",
    place_title: "Di mana lahan Anda?",
    place_hint: "Pilih wilayah, lalu kecamatan atau kota terdekat.",
    area: "Wilayah", nearest_place: "Kecamatan atau kota terdekat",
    use_location: "Pakai lokasi saya",
    location_failed: "Lokasi tidak ditemukan. Silakan pilih dari daftar.",
    location_outside: "Sepertinya Anda di luar wilayah alat ini. Silakan pilih dari daftar.",
    location_found: "Tempat terdekat: {place}",
    farm_title: "Tentang lahan Anda",
    farm_hint: "Pilih jawaban yang paling sesuai.",
    goals_title: "Apa yang paling penting bagi Anda?",
    goals_hint: "Pilih paling banyak 3.",
    goals: { no_burn: "Tanpa asap", soil_n: "Lebih hemat pupuk", cover: "Menjaga gambut dan tanah",
             low_risk: "Aman untuk dicoba", quick_income: "Cepat menghasilkan", forage: "Pakan ternak" },
    year_title: "Setahun lahan Anda sekarang",
    row_rain: "Hujan", row_fire: "Api di lahan pertanian dari satelit", row_field: "Lahan Anda",
    rain_key: "Tetes besar = hujan banyak",
    fire_key: "Titik lebih besar = lebih banyak api di bulan itu, rata-rata",
    fire_sentence: "Api di lahan pertanian atau semak terlihat dalam {km} km dari {place} pada bulan {month} di {n} dari {total} tahun terakhir.",
    fire_last: "Terakhir terlihat: {date}.",
    fire_none: "Tidak ada api di lahan pertanian atau semak dalam {km} km dari {place} pada {years}.",
    fire_missing: "Data titik api satelit untuk wilayah ini belum dimuat.",
    sat_limits: "Hanya api di lahan pertanian, semak, atau rawa yang dihitung; kebakaran hutan tidak dihitung. Satelit lewat sekitar dua kali sehari, bisa melewatkan api kecil, dan tidak tahu api itu milik siapa.",
    dry_usual: "Biasanya kering (hujan kurang dari {mm} mm): {months}.",
    dry_none: "Pada tahun biasa, hujan turun setiap bulan.",
    dry_year: "Pada tahun kering ({years}) bulan ini juga kering: {months}.",
    heavy_rain: "Sekitar {n} hari hujan sangat lebat per tahun.",
    change_title: "Satu perubahan untuk dicoba musim depan",
    change_intro_best: "Pilihan ini paling cocok dengan yang Anda pilih.",
    change_intro_baseline: "Cara Anda sekarang sudah cukup baik untuk yang Anda pilih. Jika ingin berhenti membakar, ini perubahan yang paling mudah dicoba.",
    now: "Sekarang", with_change: "Dengan perubahan ini",
    compare_title: "Dibandingkan cara Anda sekarang",
    better: "Lebih baik", same: "Sama", worse: "Lebih buruk",
    when_start: "Kapan mulai", you_need: "Yang diperlukan", work: "Tenaga kerja", could_go_wrong: "Yang bisa salah",
    ask_officer: "Tanyakan ke penyuluh pertanian (PPL)", try_small: "Coba dulu di sebagian kecil lahan Anda.",
    why_people: "Mengapa orang melakukannya", what_now: "Cara Anda sekarang",
    other_title: "Pilihan lain", long_term: "Butuh 3 tahun lebih. Perlu kelompok atau program.",
    not_for_you: "Mungkin tidak cocok untuk lahan Anda",
    disclaimer: "Ini hanya saran dari data satelit dan pengetahuan umum tentang tanaman. Anda paling tahu lahan Anda. Bicarakan dengan penyuluh pertanian sebelum mengubah apa pun.",
    share: "Bagikan", print: "Cetak atau simpan PDF", copied: "Tautan disalin",
    share_text: "Rencana lahan saya: {title}",
    officer_notes: "Catatan dari penyuluh pertanian:",
    data_page: "Untuk petugas dan juri: lihat data satelit",
    footer_data: "Data: NASA FIRMS (titik api dari satelit) dan NASA POWER (hujan, suhu, kelembapan tanah).",
    footer_ai: "Pilihan tanaman, terjemahan, dan kode disusun dengan bantuan AI (Claude). Belum diperiksa ahli pertanian atau penutur asli.",
    cat: { main: "Tanam {crop}", relay: "Kacang ditanam di sela {crop}", legume: "Kacang-kacangan", crop: "Tanaman kedua",
           perennial: "Pohon atau tanaman sepanjang tahun", mulch: "Jerami atau sisa tanaman menutup tanah", bare: "Tanah terbuka", burn: "Waktu pembakaran", fish: "Ikan atau itik" },
    crops: { maize: "jagung", rice: "padi", rice_bean: "kacang uci", mung_bean: "kacang hijau", pigeon_pea: "kacang gude",
             mucuna: "kacang koro benguk", coffee: "kopi", peanut: "kacang tanah", pineapple: "nanas", jelutung: "jelutung", sweet_corn: "jagung manis", vegetables: "sayuran", liberica: "kopi Liberika", purun: "purun", gliricidia: "gamal", cashew: "jambu mete" },
    r: {
      burns: "Memakai api", no_fire: "Tanpa api",
      legume: "{crops} menyuburkan tanah", straw_returned: "Jerami kembali ke tanah", no_legume: "Tidak ada tanaman penyubur tanah",
      crop_cover: "{crop} menutupi tanah", mulch_cover: "Jerami atau sisa tanaman menutupi tanah", bare: "Tanah terbuka di musim kering",
      nothing_new: "Tidak ada hal baru yang bisa gagal",
      fits: "{crop} cukup air bahkan di tahun kering",
      fits_normal_not_dry: "{crop} cukup air di tahun biasa, tetapi tidak di tahun kering",
      too_long: "{crop} butuh lebih banyak hujan daripada yang ada setelah panen",
      long_season: "{crop} lama tumbuh; tanaman muda berisiko mati",
      extra_income: "Jerami atau batang bisa dijual atau jadi pakan ternak", years_to_income: "Bertahun-tahun sebelum ada hasil",
      over_a_year: "Lebih dari setahun sampai panen pertama", same_income: "Penghasilan sama seperti sekarang", second_crop: "Tanaman kedua untuk dijual atau dimakan", replaces_crop: "Menggantikan padi kedua Anda, jadi penghasilan bergantung pada harganya dibanding padi",
      forage: "Menghasilkan pakan ternak", little_forage: "Sedikit pakan ternak",
      waterlogged: "Tidak untuk lahan yang sering tergenang", deep_peat: "Tidak untuk gambut dalam",
      check_peat_depth: "Periksa dulu kedalaman gambut Anda", no_drainage: "Tidak untuk lahan yang tetap basah di antara musim",
    },
  },

  ms: {
    _name: "Bahasa Melayu", _draft: true,
    demo_badge: "Contoh pelan", demo_note: "Ini contoh untuk pesawah di Chum Saeng, Nakhon Sawan, yang membakar jerami, ada sedikit pengairan, dan mahu tiada asap, kurang beli baja dan cepat dapat duit. Buat pelan untuk ladang anda sendiri dalam kira-kira tiga minit.", demo_cta: "Buat pelan untuk ladang saya",
    map_credit: "Latar: Sentinel-2 cloudless 2016 oleh EOX (mengandungi data Copernicus Sentinel yang diubah suai), CC BY 4.0.",
    already_doing: "Anda sudah buat sesuatu seperti ini", baseline_noburn: "{crop} seperti yang anda tanam sekarang, tanpa membakar", baseline_noburn_note: "Anda kata tidak membakar sisa tanaman. Itu sudah langkah paling penting; cadangan di bawah mungkin menambah manfaat.", what_common: "Amalan biasa di sini", compare_common: "Berbanding amalan biasa di sini", change_intro_none: "Tiada pilihan yang lebih baik daripada cara anda sekarang untuk matlamat yang anda pilih. Ini perubahan tanpa bakar yang paling mudah dipertimbangkan.", note_rainfed_one_crop: "Tanpa pengairan, kebanyakan bendang di sini hanya ditanam padi sekali setahun. Kalendar ini menganggap dua kali, jadi semak perbandingan dengan pegawai.",
    assume_note: "Kalendar tanaman dan lokasi daerah adalah anggaran yang perlu disemak di lapangan. Data hujan dan kelembapan tanah daripada satu titik NASA POWER, purata {y1}–{y2}.",
    map_caption: "Api di tanah pertanian dan semak dari satelit, {years} (NASA VIIRS; kebakaran hutan tidak ditunjukkan). Titik lebih besar = lebih banyak api. Bulatan = 10 km di sekitar lokasi anda.", map_hint: "Ketik nama tempat untuk memilih.",
    hero_eyebrow: "Data satelit NASA untuk ladang anda", hero_title: "Rancang musim depan tanpa membakar", hero_body: "Lihat apa yang dikesan satelit di ladang berhampiran anda, dan dapatkan satu perubahan yang boleh dicuba.", nav_place: "Lokasi", nav_farm: "Ladang", nav_goals: "Matlamat", nav_plan: "Pelan", draft_short: "Terjemahan draf", plan_for: "Pelan untuk {place}",
    tagline: "Lihat keadaan bendang anda sepanjang tahun, dan satu perubahan yang boleh dicuba.",
    language: "Bahasa",
    privacy: "Jawapan anda hanya disimpan dalam telefon ini.",
    draft_note: "Terjemahan draf — belum disemak oleh penutur asli.",
    step: "Langkah {n} daripada {total}",
    next: "Seterusnya", back: "Kembali", see_results: "Lihat pelan saya", start_over: "Mula semula", change_answers: "Ubah jawapan",
    place_title: "Di mana ladang atau bendang anda?",
    place_hint: "Pilih kawasan, kemudian pekan atau daerah terdekat.",
    area: "Kawasan", nearest_place: "Pekan atau daerah terdekat",
    use_location: "Guna lokasi saya",
    location_failed: "Lokasi tidak dapat dikesan. Sila pilih daripada senarai.",
    location_outside: "Anda mungkin di luar kawasan alat ini. Sila pilih daripada senarai.",
    location_found: "Tempat terdekat: {place}",
    farm_title: "Tentang bendang anda",
    farm_hint: "Pilih jawapan yang paling sesuai.",
    goals_title: "Apa yang paling penting bagi anda?",
    goals_hint: "Pilih tidak lebih daripada 3.",
    goals: { no_burn: "Tiada asap", soil_n: "Kurang beli baja", cover: "Jaga tanah",
             low_risk: "Selamat untuk dicuba", quick_income: "Cepat dapat duit", forage: "Makanan ternakan" },
    year_title: "Setahun bendang anda sekarang",
    row_rain: "Hujan", row_fire: "Api ladang dari satelit", row_field: "Bendang anda",
    rain_key: "Titisan besar = banyak hujan",
    fire_key: "Titik lebih besar = lebih banyak api pada bulan itu, secara purata",
    fire_sentence: "Api di tanah pertanian atau semak dikesan dalam {km} km dari {place} pada bulan {month} dalam {n} daripada {total} tahun lepas.",
    fire_last: "Kali terakhir dilihat: {date}.",
    fire_none: "Tiada api di tanah pertanian atau semak dalam {km} km dari {place} pada {years}.",
    fire_missing: "Data titik panas satelit untuk kawasan ini belum dimuatkan.",
    sat_limits: "Hanya api di tanah pertanian, semak atau paya yang dikira; kebakaran hutan tidak dikira. Satelit lalu kira-kira dua kali sehari, mungkin terlepas api kecil, dan tidak tahu api itu milik siapa.",
    dry_usual: "Biasanya kering (hujan kurang {mm} mm): {months}.",
    dry_none: "Pada tahun biasa, hujan turun setiap bulan.",
    dry_year: "Pada tahun kering ({years}) bulan ini juga kering: {months}.",
    heavy_rain: "Kira-kira {n} hari hujan sangat lebat setahun.",
    change_title: "Satu perubahan untuk dicuba musim depan",
    change_intro_best: "Pilihan ini paling sesuai dengan apa yang anda pilih.",
    change_intro_baseline: "Cara anda sekarang sudah baik untuk apa yang anda pilih. Jika mahu berhenti membakar, ini perubahan yang paling mudah dicuba.",
    now: "Sekarang", with_change: "Dengan perubahan ini",
    compare_title: "Berbanding cara anda sekarang",
    better: "Lebih baik", same: "Sama", worse: "Lebih teruk",
    when_start: "Bila mula", you_need: "Apa yang diperlukan", work: "Kerja", could_go_wrong: "Apa yang boleh jadi masalah",
    ask_officer: "Tanya pegawai pertanian atau MADA", try_small: "Cuba dahulu di sebahagian kecil bendang anda.",
    why_people: "Kenapa orang buat begini", what_now: "Cara anda sekarang",
    other_title: "Pilihan lain", long_term: "Ambil masa 3 tahun atau lebih. Perlu kumpulan atau program.",
    not_for_you: "Mungkin tidak sesuai untuk bendang anda",
    disclaimer: "Ini cadangan daripada data satelit dan pengetahuan umum tentang tanaman. Anda paling kenal bendang anda. Bincang dengan pegawai pertanian sebelum membuat perubahan.",
    share: "Kongsi", print: "Cetak atau simpan PDF", copied: "Pautan disalin",
    share_text: "Pelan bendang saya: {title}",
    officer_notes: "Catatan daripada pegawai pertanian:",
    data_page: "Untuk pegawai dan juri: lihat data satelit",
    footer_data: "Data: NASA FIRMS (titik panas dari satelit) dan NASA POWER (hujan, suhu, kelembapan tanah).",
    footer_ai: "Pilihan tanaman, terjemahan dan kod dirangka dengan bantuan AI (Claude). Belum disemak oleh pakar pertanian atau penutur asli.",
    cat: { main: "Tanam {crop}", relay: "Kacang ditanam di celah {crop}", legume: "Kekacang", crop: "Tanaman kedua",
           perennial: "Pokok atau tanaman sepanjang tahun", mulch: "Jerami ditinggal di atas tanah", bare: "Tanah terdedah", burn: "Masa pembakaran", fish: "Ikan atau itik" },
    crops: { maize: "jagung", rice: "padi", rice_bean: "kacang beras", mung_bean: "kacang hijau", pigeon_pea: "kacang dal",
             mucuna: "kacang baldu", coffee: "kopi", peanut: "kacang tanah", pineapple: "nanas", jelutung: "jelutong", sweet_corn: "jagung manis", vegetables: "sayur-sayuran", liberica: "kopi Liberica", purun: "purun", gliricidia: "gamal", cashew: "gajus" },
    r: {
      burns: "Guna api", no_fire: "Tidak perlu api",
      legume: "{crops} menyuburkan tanah", straw_returned: "Jerami kembali ke dalam tanah", no_legume: "Tiada tanaman penyubur tanah",
      crop_cover: "{crop} menutup tanah", mulch_cover: "Jerami menutup tanah", bare: "Tanah terdedah pada musim kering",
      nothing_new: "Tiada perkara baharu yang boleh gagal",
      fits: "{crop} cukup air walaupun pada tahun kering",
      fits_normal_not_dry: "{crop} cukup air pada tahun biasa, tetapi tidak pada tahun kering",
      too_long: "{crop} perlu lebih banyak hujan daripada yang ada selepas menuai",
      long_season: "{crop} lambat membesar; anak pokok berisiko mati",
      extra_income: "Jerami atau batang boleh dijual atau jadi makanan ternakan", years_to_income: "Bertahun-tahun sebelum ada hasil",
      over_a_year: "Lebih setahun sebelum tuaian pertama", same_income: "Pendapatan sama seperti sekarang", second_crop: "Tanaman kedua untuk dijual atau dimakan", replaces_crop: "Menggantikan padi kedua anda, jadi pendapatan bergantung pada harganya berbanding padi",
      forage: "Memberi makanan ternakan", little_forage: "Sedikit makanan ternakan",
      waterlogged: "Tidak sesuai untuk tanah yang selalu bertakung air", deep_peat: "Tidak sesuai untuk gambut dalam",
      check_peat_depth: "Semak dahulu kedalaman gambut anda", no_drainage: "Tidak sesuai untuk bendang yang kekal basah antara musim",
    },
  },
};

// Region-specific text: area names, farming system, goal labels, questions and answers — all four languages.
// DRAFT AI translations (Claude); need native-speaker review.
window.I18N_REGION = {
 "nan": {
  "area": {
   "en": "Nan, northern Thailand",
   "th": "จังหวัดน่าน",
   "id": "Nan, Thailand utara",
   "ms": "Nan, utara Thailand"
  },
  "system": {
   "en": "Feed maize on hillsides",
   "th": "ข้าวโพดเลี้ยงสัตว์บนที่ลาดชัน",
   "id": "Jagung pakan ternak di lereng bukit",
   "ms": "Jagung makanan ternakan di lereng bukit"
  },
  "goals": {
   "cover": {
    "en": "Keep soil from washing away",
    "th": "กันหน้าดินถูกชะล้าง",
    "id": "Mencegah tanah tergerus",
    "ms": "Elak tanah dihakis"
   }
  },
  "q": {
   "residue": {
    "en": "After the maize harvest, what do you usually do with the stalks and leaves?",
    "th": "หลังเก็บข้าวโพด ท่านจัดการต้นและใบที่เหลืออย่างไร",
    "id": "Setelah panen jagung, batang dan daunnya biasanya diapakan?",
    "ms": "Selepas menuai jagung, batang dan daunnya biasanya dibuat apa?",
    "o": {
     "burn": {
      "en": "Burn them",
      "th": "เผา",
      "id": "Dibakar",
      "ms": "Dibakar"
     },
     "plough": {
      "en": "Plough them in",
      "th": "ไถกลบ",
      "id": "Dibenamkan ke tanah",
      "ms": "Dibajak masuk ke tanah"
     },
     "mulch": {
      "en": "Leave them on the ground",
      "th": "ทิ้งไว้คลุมดิน",
      "id": "Dibiarkan menutupi tanah",
      "ms": "Dibiarkan menutup tanah"
     },
     "feed": {
      "en": "Give them to animals",
      "th": "ให้สัตว์กิน",
      "id": "Untuk pakan ternak",
      "ms": "Untuk makanan ternakan"
     }
    }
   },
   "slope": {
    "en": "How steep is your field?",
    "th": "แปลงของท่านลาดชันแค่ไหน",
    "id": "Seberapa curam lahan Anda?",
    "ms": "Berapa curam ladang anda?",
    "o": {
     "flat": {
      "en": "Flat",
      "th": "ราบ",
      "id": "Datar",
      "ms": "Rata"
     },
     "gentle": {
      "en": "A little slope",
      "th": "ลาดเล็กน้อย",
      "id": "Agak miring",
      "ms": "Sedikit cerun"
     },
     "steep": {
      "en": "Steep",
      "th": "ลาดชันมาก",
      "id": "Curam",
      "ms": "Curam"
     }
    }
   },
   "water": {
    "en": "In the dry season, can you water your crops?",
    "th": "หน้าแล้ง ท่านมีน้ำรดพืชไหม",
    "id": "Saat kemarau, bisakah Anda mengairi tanaman?",
    "ms": "Pada musim kemarau, bolehkah anda mengairi tanaman?",
    "o": {
     "rain": {
      "en": "No, rain only",
      "th": "ไม่มี ใช้น้ำฝนอย่างเดียว",
      "id": "Tidak, hanya air hujan",
      "ms": "Tidak, air hujan sahaja"
     },
     "some": {
      "en": "Yes, some water",
      "th": "มีน้ำบ้าง",
      "id": "Ya, ada sedikit air",
      "ms": "Ya, ada sedikit air"
     }
    }
   },
   "animals": {
    "en": "Do you keep cattle, buffalo or goats?",
    "th": "ท่านเลี้ยงวัว ควาย หรือแพะไหม",
    "id": "Apakah Anda memelihara sapi, kerbau, atau kambing?",
    "ms": "Adakah anda membela lembu, kerbau atau kambing?",
    "o": {
     "yes": {
      "en": "Yes",
      "th": "ใช่",
      "id": "Ya",
      "ms": "Ya"
     },
     "no": {
      "en": "No",
      "th": "ไม่ใช่",
      "id": "Tidak",
      "ms": "Tidak"
     }
    }
   }
  }
 },
 "kedah": {
  "area": {
   "en": "MADA rice area, Kedah and Perlis",
   "th": "พื้นที่นาข้าว MADA รัฐเกดะห์และเปอร์ลิส",
   "id": "Kawasan padi MADA, Kedah dan Perlis",
   "ms": "Kawasan MADA, Kedah dan Perlis"
  },
  "system": {
   "en": "Two rice seasons a year",
   "th": "ทำนาปีละ 2 ครั้ง",
   "id": "Padi dua musim setahun",
   "ms": "Padi dua musim setahun"
  },
  "q": {
   "residue": {
    "en": "After harvest, what do you usually do with the straw?",
    "th": "หลังเก็บเกี่ยว ท่านจัดการฟางข้าวอย่างไร",
    "id": "Setelah panen, jeraminya biasanya diapakan?",
    "ms": "Selepas menuai, jerami biasanya dibuat apa?",
    "o": {
     "burn": {
      "en": "Burn it",
      "th": "เผา",
      "id": "Dibakar",
      "ms": "Dibakar"
     },
     "plough": {
      "en": "Plough it in",
      "th": "ไถกลบ",
      "id": "Dibenamkan ke tanah",
      "ms": "Dibajak masuk"
     },
     "bale": {
      "en": "Bale it or someone collects it",
      "th": "อัดเป็นก้อน หรือมีคนมาเก็บ",
      "id": "Dibal atau diambil orang",
      "ms": "Dibal atau dikutip orang"
     },
     "leave": {
      "en": "Leave it",
      "th": "ทิ้งไว้",
      "id": "Dibiarkan",
      "ms": "Dibiarkan"
     }
    }
   },
   "drains": {
    "en": "Between seasons, does your field dry out?",
    "th": "ระหว่างฤดู แปลงนาของท่านแห้งไหม",
    "id": "Di antara musim, apakah sawah Anda kering?",
    "ms": "Antara musim, adakah bendang anda kering?",
    "o": {
     "yes": {
      "en": "Yes, it dries",
      "th": "แห้ง",
      "id": "Ya, kering",
      "ms": "Ya, kering"
     },
     "no": {
      "en": "No, it stays wet",
      "th": "ไม่แห้ง ยังเปียกอยู่",
      "id": "Tidak, tetap basah",
      "ms": "Tidak, kekal basah"
     }
    }
   },
   "animals": {
    "en": "Do you keep cattle or goats?",
    "th": "ท่านเลี้ยงวัวหรือแพะไหม",
    "id": "Apakah Anda memelihara sapi atau kambing?",
    "ms": "Adakah anda membela lembu atau kambing?",
    "o": {
     "yes": {
      "en": "Yes",
      "th": "ใช่",
      "id": "Ya",
      "ms": "Ya"
     },
     "no": {
      "en": "No",
      "th": "ไม่ใช่",
      "id": "Tidak",
      "ms": "Tidak"
     }
    }
   }
  }
 },
 "pulang_pisau": {
  "area": {
   "en": "Pulang Pisau, Central Kalimantan",
   "th": "ปูลังปีเซา กาลีมันตันกลาง",
   "id": "Pulang Pisau, Kalimantan Tengah",
   "ms": "Pulang Pisau, Kalimantan Tengah"
  },
  "system": {
   "en": "Rice and food crops on peat land",
   "th": "ข้าวและพืชอาหารบนดินพรุ",
   "id": "Padi dan tanaman pangan di lahan gambut",
   "ms": "Padi dan tanaman makanan di tanah gambut"
  },
  "goals": {
   "cover": {
    "en": "Protect the peat",
    "th": "ปกป้องดินพรุ",
    "id": "Menjaga gambut",
    "ms": "Jaga tanah gambut"
   }
  },
  "q": {
   "residue": {
    "en": "How do you usually prepare your land before planting?",
    "th": "ก่อนปลูก ท่านเตรียมพื้นที่อย่างไร",
    "id": "Bagaimana Bapak/Ibu biasanya menyiapkan lahan sebelum tanam?",
    "ms": "Bagaimana anda biasanya menyediakan tanah sebelum menanam?",
    "o": {
     "fire": {
      "en": "With fire",
      "th": "ใช้ไฟ",
      "id": "Dengan api",
      "ms": "Dengan api"
     },
     "slash": {
      "en": "Cut and pile, no fire",
      "th": "ตัดและกองไว้ ไม่ใช้ไฟ",
      "id": "Tebas dan tumpuk, tanpa api",
      "ms": "Tebas dan longgok, tanpa api"
     },
     "spray": {
      "en": "Spray weed killer",
      "th": "ฉีดยาฆ่าหญ้า",
      "id": "Semprot herbisida",
      "ms": "Sembur racun rumpai"
     },
     "other": {
      "en": "Another way",
      "th": "วิธีอื่น",
      "id": "Cara lain",
      "ms": "Cara lain"
     }
    }
   },
   "standing_water": {
    "en": "In the rainy season, does water stand on your field?",
    "th": "หน้าฝน มีน้ำขังในแปลงของท่านไหม",
    "id": "Saat musim hujan, apakah lahan Anda tergenang air?",
    "ms": "Pada musim hujan, adakah air bertakung di ladang anda?",
    "o": {
     "often": {
      "en": "Often",
      "th": "บ่อย",
      "id": "Sering",
      "ms": "Kerap"
     },
     "sometimes": {
      "en": "Sometimes",
      "th": "บางครั้ง",
      "id": "Kadang-kadang",
      "ms": "Kadang-kadang"
     },
     "never": {
      "en": "Never",
      "th": "ไม่เคย",
      "id": "Tidak pernah",
      "ms": "Tidak pernah"
     }
    }
   },
   "peat_depth": {
    "en": "How deep is the peat on your land?",
    "th": "ดินพรุในแปลงของท่านลึกแค่ไหน",
    "id": "Seberapa dalam gambut di lahan Anda?",
    "ms": "Berapa dalam tanah gambut di ladang anda?",
    "o": {
     "shallow": {
      "en": "Shallow (less than 1 metre)",
      "th": "ตื้น (น้อยกว่า 1 เมตร)",
      "id": "Dangkal (kurang dari 1 meter)",
      "ms": "Cetek (kurang daripada 1 meter)"
     },
     "deep": {
      "en": "Deep (1 metre or more)",
      "th": "ลึก (1 เมตรขึ้นไป)",
      "id": "Dalam (1 meter atau lebih)",
      "ms": "Dalam (1 meter atau lebih)"
     },
     "unknown": {
      "en": "I don't know",
      "th": "ไม่ทราบ",
      "id": "Tidak tahu",
      "ms": "Tidak tahu"
     }
    }
   }
  }
 },
 "oki": {
  "area": {
   "en": "Ogan Komering Ilir (OKI), South Sumatra",
   "th": "โอกันโกเมอริงอีลีร์ (OKI) สุมาตราใต้",
   "id": "Ogan Komering Ilir (OKI), Sumatera Selatan",
   "ms": "Ogan Komering Ilir (OKI), Sumatera Selatan"
  },
  "system": {
   "en": "Swamp rice on peat and lebak land",
   "th": "ข้าวในพื้นที่ลุ่มน้ำขังและดินพรุ",
   "id": "Padi rawa di lahan gambut dan lebak",
   "ms": "Padi paya di tanah gambut dan lebak"
  },
  "goals": {
   "cover": {
    "en": "Protect the peat",
    "th": "ปกป้องดินพรุ",
    "id": "Menjaga gambut",
    "ms": "Jaga tanah gambut"
   }
  },
  "q": {
   "residue": {
    "en": "How do you usually prepare your land before planting?",
    "th": "ก่อนปลูก ท่านเตรียมพื้นที่อย่างไร",
    "id": "Bagaimana Bapak/Ibu biasanya menyiapkan lahan sebelum tanam?",
    "ms": "Bagaimana anda biasanya menyediakan tanah sebelum menanam?",
    "o": {
     "fire": {
      "en": "With fire",
      "th": "ใช้ไฟ",
      "id": "Dengan api",
      "ms": "Dengan api"
     },
     "slash": {
      "en": "Cut and pile, no fire",
      "th": "ตัดและกองไว้ ไม่ใช้ไฟ",
      "id": "Tebas dan tumpuk, tanpa api",
      "ms": "Tebas dan longgok, tanpa api"
     },
     "spray": {
      "en": "Spray weed killer",
      "th": "ฉีดยาฆ่าหญ้า",
      "id": "Semprot herbisida",
      "ms": "Sembur racun rumpai"
     },
     "other": {
      "en": "Another way",
      "th": "วิธีอื่น",
      "id": "Cara lain",
      "ms": "Cara lain"
     }
    }
   },
   "standing_water": {
    "en": "In the rainy season, does water stand on your field?",
    "th": "หน้าฝน มีน้ำขังในแปลงของท่านไหม",
    "id": "Saat musim hujan, apakah lahan Anda tergenang air?",
    "ms": "Pada musim hujan, adakah air bertakung di ladang anda?",
    "o": {
     "often": {
      "en": "Often",
      "th": "บ่อย",
      "id": "Sering",
      "ms": "Kerap"
     },
     "sometimes": {
      "en": "Sometimes",
      "th": "บางครั้ง",
      "id": "Kadang-kadang",
      "ms": "Kadang-kadang"
     },
     "never": {
      "en": "Never",
      "th": "ไม่เคย",
      "id": "Tidak pernah",
      "ms": "Tidak pernah"
     }
    }
   },
   "animals": {
    "en": "Do you keep fish, ducks or swamp buffalo?",
    "th": "ท่านเลี้ยงปลา เป็ด หรือควายน้ำไหม",
    "id": "Apakah Anda memelihara ikan, itik, atau kerbau rawa?",
    "ms": "Adakah anda membela ikan, itik atau kerbau paya?",
    "o": {
     "yes": {
      "en": "Yes",
      "th": "ใช่",
      "id": "Ya",
      "ms": "Ya"
     },
     "no": {
      "en": "No",
      "th": "ไม่ใช่",
      "id": "Tidak",
      "ms": "Tidak"
     }
    }
   }
  }
 },
 "kubu_raya": {
  "area": {
   "en": "Kubu Raya, West Kalimantan",
   "th": "กูบูรายา กาลีมันตันตะวันตก",
   "id": "Kubu Raya, Kalimantan Barat",
   "ms": "Kubu Raya, Kalimantan Barat"
  },
  "system": {
   "en": "Vegetables, maize and pineapple on peat",
   "th": "ผัก ข้าวโพด และสับปะรดบนดินพรุ",
   "id": "Sayur, jagung, dan nanas di lahan gambut",
   "ms": "Sayur, jagung dan nanas di tanah gambut"
  },
  "goals": {
   "cover": {
    "en": "Protect the peat",
    "th": "ปกป้องดินพรุ",
    "id": "Menjaga gambut",
    "ms": "Jaga tanah gambut"
   }
  },
  "q": {
   "residue": {
    "en": "How do you usually prepare your land before planting?",
    "th": "ก่อนปลูก ท่านเตรียมพื้นที่อย่างไร",
    "id": "Bagaimana Bapak/Ibu biasanya menyiapkan lahan sebelum tanam?",
    "ms": "Bagaimana anda biasanya menyediakan tanah sebelum menanam?",
    "o": {
     "fire": {
      "en": "With fire",
      "th": "ใช้ไฟ",
      "id": "Dengan api",
      "ms": "Dengan api"
     },
     "slash": {
      "en": "Cut and pile, no fire",
      "th": "ตัดและกองไว้ ไม่ใช้ไฟ",
      "id": "Tebas dan tumpuk, tanpa api",
      "ms": "Tebas dan longgok, tanpa api"
     },
     "spray": {
      "en": "Spray weed killer",
      "th": "ฉีดยาฆ่าหญ้า",
      "id": "Semprot herbisida",
      "ms": "Sembur racun rumpai"
     },
     "other": {
      "en": "Another way",
      "th": "วิธีอื่น",
      "id": "Cara lain",
      "ms": "Cara lain"
     }
    }
   },
   "peat_depth": {
    "en": "How deep is the peat on your land?",
    "th": "ดินพรุในแปลงของท่านลึกแค่ไหน",
    "id": "Seberapa dalam gambut di lahan Anda?",
    "ms": "Berapa dalam tanah gambut di ladang anda?",
    "o": {
     "shallow": {
      "en": "Shallow (less than 1 metre)",
      "th": "ตื้น (น้อยกว่า 1 เมตร)",
      "id": "Dangkal (kurang dari 1 meter)",
      "ms": "Cetek (kurang daripada 1 meter)"
     },
     "deep": {
      "en": "Deep (1 metre or more)",
      "th": "ลึก (1 เมตรขึ้นไป)",
      "id": "Dalam (1 meter atau lebih)",
      "ms": "Dalam (1 meter atau lebih)"
     },
     "unknown": {
      "en": "I don't know",
      "th": "ไม่ทราบ",
      "id": "Tidak tahu",
      "ms": "Tidak tahu"
     }
    }
   },
   "standing_water": {
    "en": "In the rainy season, does water stand on your field?",
    "th": "หน้าฝน มีน้ำขังในแปลงของท่านไหม",
    "id": "Saat musim hujan, apakah lahan Anda tergenang air?",
    "ms": "Pada musim hujan, adakah air bertakung di ladang anda?",
    "o": {
     "often": {
      "en": "Often",
      "th": "บ่อย",
      "id": "Sering",
      "ms": "Kerap"
     },
     "sometimes": {
      "en": "Sometimes",
      "th": "บางครั้ง",
      "id": "Kadang-kadang",
      "ms": "Kadang-kadang"
     },
     "never": {
      "en": "Never",
      "th": "ไม่เคย",
      "id": "Tidak pernah",
      "ms": "Tidak pernah"
     }
    }
   }
  }
 },
 "sumbawa": {
  "area": {
   "en": "Sumbawa, Dompu and Bima (NTB)",
   "th": "ซุมบาวา ดมปู และบีมา (นูซาเต็งการาตะวันตก)",
   "id": "Sumbawa, Dompu, dan Bima (NTB)",
   "ms": "Sumbawa, Dompu dan Bima (NTB)"
  },
  "system": {
   "en": "Maize on dry hillsides, with cattle",
   "th": "ข้าวโพดบนเนินเขาแห้งแล้ง และเลี้ยงวัว",
   "id": "Jagung di lahan kering berbukit, dengan ternak sapi",
   "ms": "Jagung di lereng bukit kering, dengan ternakan lembu"
  },
  "goals": {
   "cover": {
    "en": "Keep soil from washing away",
    "th": "กันหน้าดินถูกชะล้าง",
    "id": "Mencegah tanah tergerus",
    "ms": "Elak tanah dihakis"
   }
  },
  "q": {
   "residue": {
    "en": "After the maize harvest, what do you usually do with the stalks?",
    "th": "หลังเก็บข้าวโพด ท่านจัดการต้นข้าวโพดอย่างไร",
    "id": "Setelah panen jagung, batangnya biasanya diapakan?",
    "ms": "Selepas menuai jagung, batangnya biasanya dibuat apa?",
    "o": {
     "burn": {
      "en": "Burn them",
      "th": "เผา",
      "id": "Dibakar",
      "ms": "Dibakar"
     },
     "feed": {
      "en": "Give them to cattle",
      "th": "ให้วัวกิน",
      "id": "Untuk pakan sapi",
      "ms": "Untuk makanan lembu"
     },
     "leave": {
      "en": "Leave them on the field",
      "th": "ทิ้งไว้ในแปลง",
      "id": "Dibiarkan di lahan",
      "ms": "Dibiarkan di ladang"
     },
     "plough": {
      "en": "Plough them in",
      "th": "ไถกลบ",
      "id": "Dibenamkan ke tanah",
      "ms": "Dibajak masuk ke tanah"
     }
    }
   },
   "slope": {
    "en": "How steep is your field?",
    "th": "แปลงของท่านลาดชันแค่ไหน",
    "id": "Seberapa curam lahan Anda?",
    "ms": "Berapa curam ladang anda?",
    "o": {
     "flat": {
      "en": "Flat",
      "th": "ราบ",
      "id": "Datar",
      "ms": "Rata"
     },
     "gentle": {
      "en": "A little slope",
      "th": "ลาดเล็กน้อย",
      "id": "Agak miring",
      "ms": "Sedikit cerun"
     },
     "steep": {
      "en": "Steep",
      "th": "ลาดชันมาก",
      "id": "Curam",
      "ms": "Curam"
     }
    }
   },
   "animals": {
    "en": "Do you keep cattle or goats?",
    "th": "ท่านเลี้ยงวัวหรือแพะไหม",
    "id": "Apakah Anda memelihara sapi atau kambing?",
    "ms": "Adakah anda membela lembu atau kambing?",
    "o": {
     "yes": {
      "en": "Yes",
      "th": "ใช่",
      "id": "Ya",
      "ms": "Ya"
     },
     "no": {
      "en": "No",
      "th": "ไม่ใช่",
      "id": "Tidak",
      "ms": "Tidak"
     }
    }
   }
  }
 },
 "nakhon_sawan": {
  "area": {
   "en": "Nakhon Sawan, central Thailand",
   "th": "จังหวัดนครสวรรค์",
   "id": "Nakhon Sawan, Thailand tengah",
   "ms": "Nakhon Sawan, Thailand tengah"
  },
  "system": {
   "en": "Irrigated rice on the central plains",
   "th": "นาข้าวเขตชลประทานในที่ราบภาคกลาง",
   "id": "Padi beririgasi di dataran tengah",
   "ms": "Padi berpengairan di dataran tengah"
  },
  "q": {
   "residue": {
    "en": "After harvest, what do you usually do with the straw and stubble?",
    "th": "หลังเก็บเกี่ยว ท่านจัดการฟางและตอซังอย่างไร",
    "id": "Setelah panen, jerami dan tunggulnya biasanya diapakan?",
    "ms": "Selepas menuai, jerami dan tunggul biasanya dibuat apa?",
    "o": {
     "burn": {
      "en": "Burn it",
      "th": "เผา",
      "id": "Dibakar",
      "ms": "Dibakar"
     },
     "plough": {
      "en": "Plough it in",
      "th": "ไถกลบ",
      "id": "Dibenamkan ke tanah",
      "ms": "Dibajak masuk"
     },
     "bale": {
      "en": "Bale it or someone collects it",
      "th": "อัดเป็นก้อน หรือมีคนมาเก็บ",
      "id": "Dibal atau diambil orang",
      "ms": "Dibal atau dikutip orang"
     },
     "leave": {
      "en": "Leave it",
      "th": "ทิ้งไว้",
      "id": "Dibiarkan",
      "ms": "Dibiarkan"
     }
    }
   },
   "drains": {
    "en": "After harvest, does your field dry out?",
    "th": "หลังเก็บเกี่ยว แปลงนาของท่านแห้งไหม",
    "id": "Setelah panen, apakah sawah Anda kering?",
    "ms": "Selepas menuai, adakah bendang anda kering?",
    "o": {
     "yes": {
      "en": "Yes, it dries",
      "th": "แห้ง",
      "id": "Ya, kering",
      "ms": "Ya, kering"
     },
     "no": {
      "en": "No, it stays wet",
      "th": "ไม่แห้ง ยังเปียกอยู่",
      "id": "Tidak, tetap basah",
      "ms": "Tidak, kekal basah"
     }
    }
   },
   "water": {
    "en": "Do you get irrigation water in the dry season?",
    "th": "หน้าแล้ง ท่านได้น้ำชลประทานไหม",
    "id": "Apakah Anda mendapat air irigasi di musim kemarau?",
    "ms": "Adakah anda mendapat air pengairan pada musim kemarau?",
    "o": {
     "rain": {
      "en": "No, rain only",
      "th": "ไม่ได้ ใช้น้ำฝนอย่างเดียว",
      "id": "Tidak, hanya air hujan",
      "ms": "Tidak, air hujan sahaja"
     },
     "some": {
      "en": "Yes, some water",
      "th": "ได้บ้าง",
      "id": "Ya, ada sedikit air",
      "ms": "Ya, ada sedikit air"
     }
    }
   },
   "animals": {
    "en": "Do you keep cattle or buffalo?",
    "th": "ท่านเลี้ยงวัวหรือควายไหม",
    "id": "Apakah Anda memelihara sapi atau kerbau?",
    "ms": "Adakah anda membela lembu atau kerbau?",
    "o": {
     "yes": {
      "en": "Yes",
      "th": "ใช่",
      "id": "Ya",
      "ms": "Ya"
     },
     "no": {
      "en": "No",
      "th": "ไม่ใช่",
      "id": "Tidak",
      "ms": "Tidak"
     }
    }
   }
  },
  "fire_note": {
   "en": "Satellites cannot tell rice-straw fires from sugarcane fires. Some of the burning seen here from December to March is likely sugarcane, which this plan does not cover.",
   "th": "ดาวเทียมแยกไม่ได้ว่าเป็นไฟเผาฟางข้าวหรือไฟเผาอ้อย ไฟบางส่วนที่เห็นที่นี่ช่วงธันวาคม–มีนาคมน่าจะมาจากอ้อย ซึ่งแผนนี้ไม่ครอบคลุม",
   "id": "Satelit tidak bisa membedakan api jerami padi dari api tebu. Sebagian pembakaran yang terlihat di sini pada Desember–Maret kemungkinan dari tebu, yang tidak dicakup rencana ini.",
   "ms": "Satelit tidak dapat membezakan api jerami padi daripada api tebu. Sebahagian pembakaran yang dilihat di sini dari Disember hingga Mac mungkin daripada tebu, yang tidak diliputi pelan ini."
  }
 }
};
