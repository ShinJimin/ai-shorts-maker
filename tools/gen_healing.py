import json, os
OUT = "D:/AI 작업 공간/Claude-Projects/youtube-video/prompts/감성풍경"
SUF = ", vertical 9:16, photorealistic, cinematic, shallow depth of field, no text, no people, no faces"
BASE = ["감성풍경", "힐링", "쇼츠", "shorts"]
E = []
def ep(slug, title, hook, target, music, scenes, desc, tags):
    E.append((slug, title, hook, target, music, scenes, desc, tags))

ep("노을-호숫가-랜턴", "노을 지는 호숫가, 랜턴 하나", "오늘도 수고했어요", "둘다",
 "잔잔한 어쿠스틱 기타와 부드러운 피아노, 느린 템포, 따뜻한 로파이 질감",
 [(6,"Wide shot of a calm lake at sunset, tall pine trees on the shore, green grass in the foreground, a glowing warm lantern on the grass, golden orange sky reflecting on still water, camera slowly dollies forward toward the lantern, serene peaceful mood","호숫가에 노을이 내려요","오늘 하루, 정말 길었죠."),
  (6,"Close-up of a glowing lantern on the grass, warm flame flicker, soft bokeh of the lake in background, golden hour backlight, tiny dust particles floating, slow gentle push-in, cozy mood","랜턴 불빛 하나면 충분해요","잠깐 숨 돌려도 괜찮아요."),
  (6,"Low angle through pine branches toward the sunset, sun rays filtering through needles, slight breeze moving branches, slow upward tilt, warm lens glow, tranquil mood","소나무 사이로 스며드는 빛","서두르지 않아도 해는 지고,"),
  (6,"Gentle ripples on a lake surface reflecting pink and amber clouds, a few reeds in the foreground swaying, slow lateral glide, soft dusk haze, calm mood","물결도 천천히 흘러가요","내일은 또 새로운 빛이 올 거예요."),
  (6,"Wide dusk shot of the lakeside, lantern glowing in blue hour, first stars appearing, slow pull-back crane movement, peaceful nostalgic mood","오늘도 잘 버텼어요","그걸로 충분해요.")],
 "노을 지는 호숫가에서 랜턴 하나 켜고 잠시 쉬어가요. 하루의 피로를 내려놓는 힐링 영상입니다.", ["노을","호수","랜턴","캠핑감성"])

ep("비오는-창가", "비 오는 날 창가에서", "비 소리, 같이 들어요", "pickle",
 "빗소리 ASMR 위에 부드러운 피아노, 아주 느리고 포근한 분위기",
 [(5,"Close-up of rain droplets sliding down a large window pane, blurred warm city lights in the background bokeh, grey blue overcast tone, static camera with subtle rack focus, melancholic cozy mood","창밖엔 비가 내려요","오늘은 비가 와서 다행이에요."),
  (6,"Interior windowsill with a steaming ceramic mug of tea, a folded wool blanket and an open book, rain streaking the window behind, soft window light, slow push-in, cozy warm mood","따뜻한 차 한 잔","아무것도 안 해도 되는 날."),
  (6,"Macro shot of a single raindrop gathering on the glass then running down, reflections of a blurry street, slow motion, tranquil mood","톡, 톡, 토독","빗소리가 마음을 씻어 줘요."),
  (6,"Wide shot of a rainy street seen from a window, wet pavement reflecting streetlamps, empty street, slow drift sideways, calm moody atmosphere","젖은 거리도 예뻐요","젖은 날에도 빛은 있어요."),
  (6,"Warm desk lamp glowing beside the rainy window, steam curling from the mug, very slow zoom out, comforting mood","천천히 쉬어가요","오늘 밤은 푹 쉬어요.")],
 "비 오는 창가에서 빗소리와 함께 쉬어가는 영상. 공부, 휴식, 수면 배경으로 좋아요.", ["비오는날","빗소리","창가","ASMR"])

ep("눈오는-오두막", "눈 오는 밤, 작은 오두막", "여긴 따뜻해요", "codex",
 "느리고 포근한 오르골과 스트링, 겨울밤 분위기",
 [(6,"Wide establishing shot of a small wooden cabin in a snowy pine forest at blue hour, warm yellow light glowing from the windows, snow falling softly, slow cinematic dolly toward the cabin, peaceful mood","눈 내리는 숲속 오두막","세상이 조용해지는 밤,"),
  (5,"Close-up of snowflakes drifting past a glowing cabin window, warm light on the snow, shallow depth of field, slow motion, cozy mood","창문 너머 따뜻한 불빛","바깥은 추워도,"),
  (6,"Chimney smoke rising into the snowy night sky, pine trees heavy with snow, faint stars between clouds, slow upward tilt, serene mood","굴뚝에서 피어오르는 연기","누군가의 온기가 기다려요."),
  (6,"Interior of the cabin with a crackling fireplace, wool blanket on an armchair, steaming mug on a wooden table, slow push-in, warm amber glow, no people","타닥타닥 벽난로","당신의 자리도 여기 있어요."),
  (6,"Final wide shot of the cabin in falling snow, fading to a calm dark blue, slow pull-back, magical quiet mood","푹 쉬어요","오늘은 여기서 쉬어 가요.")],
 "눈 내리는 밤 작은 오두막의 따뜻한 풍경. 겨울밤 힐링 영상.", ["눈","오두막","겨울","벽난로"])

ep("새벽-바다", "새벽 바다가 건네는 말", "새벽 바다, 가본 적 있나요", "pickle",
 "잔잔한 파도 소리와 앰비언트 신스 패드, 몽환적이고 넓은 느낌",
 [(6,"Aerial shot of a calm ocean at pre-dawn, deep blue and violet sky with thin pink horizon line, gentle waves, slow forward drone movement, serene mood","동트기 전, 바다","가장 어두운 시간 뒤에,"),
  (6,"Waves rolling onto an empty sandy beach at dawn, foam spreading and retreating, soft pastel sky, low angle, slow tracking along the shore, tranquil mood","밀려오는 파도","언제나 아침이 와요."),
  (6,"Close-up of foam and wet sand reflecting the first orange light, slow motion, shimmering, peaceful mood","반짝이는 물거품","지나간 건 파도처럼 흘러가요."),
  (6,"Sun rising at the ocean horizon, golden light spreading across water, seagulls as tiny silhouettes, slow camera tilt up, hopeful mood","수평선 위로 해가 떠올라요","당신의 아침도 곧 밝아 올 거예요.")],
 "새벽 바다의 파도와 일출. 마음이 복잡할 때 보는 힐링 영상.", ["새벽바다","일출","파도","바다"])

ep("도시-야경-빗길", "비 갠 밤, 도시의 불빛", "도시도 쉬어 가요", "codex",
 "로파이 재즈 힙합, 느린 비트, 밤 드라이브 느낌",
 [(6,"Wet city street at night after rain, neon and car lights reflecting on asphalt, empty crosswalk, slow forward dolly, teal and orange cinematic grade, calm mood","비 갠 밤의 도시","반짝이는 불빛마다,"),
  (5,"Close-up of traffic lights bokeh through a rain-speckled glass, soft colorful circles, slow rack focus, dreamy mood","번지는 신호등 불빛","누군가의 하루가 있어요."),
  (6,"Aerial view of a city skyline at night with glittering windows, low mist between towers, slow drone glide, peaceful mood","별처럼 켜진 창문들","당신의 하루도 빛나고 있었어요."),
  (6,"Rooftop ledge overlooking the city lights, puddle reflecting skyline, no people, slow pan, quiet reflective mood","조용한 옥상에서","이제 그만 내려놓아도 돼요."),
  (6,"Quiet alley with a single warm street lamp and wet cobblestone, steam rising from a vent, slow push-in, nostalgic mood","오늘도 수고했어요","편안한 밤 되세요.")],
 "비 그친 밤 도시의 야경. 퇴근길 위로가 되는 힐링 영상.", ["도시야경","야경","로파이","퇴근길"])

ep("잠오는-숲속-빗소리", "숲속 빗소리 숙면 영상", "눈을 감고 들어보세요", "pickle",
 "깊고 낮은 앰비언트 드론, 빗소리, 매우 느리고 잠이 오는 분위기",
 [(8,"Dense green forest in gentle rain, large ferns and moss, mist between trees, raindrops falling on leaves, very slow forward glide, deep calm mood","숲에 비가 내려요","숨을 깊게 들이쉬고,"),
  (8,"Macro of raindrops on a large green leaf, slow motion, droplets dripping, soft green light, tranquil mood","잎사귀 위의 빗방울","천천히 내쉬어요."),
  (8,"Stream flowing over mossy rocks in a misty forest, long exposure silky water, slow lateral drift, hypnotic calm mood","졸졸 흐르는 계곡","생각은 흘려보내요."),
  (8,"Misty forest slowly darkening into blue night, fireflies faintly glowing, slow pull-back, dreamy sleepy mood","잘 자요","푹 자요, 내일은 가벼울 거예요.")],
 "숲속 빗소리로 잠드는 숙면 영상. 불면, 휴식에 추천.", ["숙면","잠오는영상","빗소리","ASMR"])

ep("벚꽃-봄길", "벚꽃 흩날리는 봄길", "봄이 왔어요", "codex",
 "밝고 맑은 피아노와 바이올린, 봄 햇살 같은 따뜻한 분위기",
 [(6,"Tunnel of blooming cherry blossom trees along an empty path, pink petals falling in the breeze, soft sunlight, slow dolly forward, dreamy spring mood","벚꽃 터널을 걸어요","괜찮아요, 봄은 와요."),
  (5,"Close-up of cherry blossom petals drifting through sunlight, slow motion, creamy bokeh, gentle mood","흩날리는 꽃잎","겨울이 길었어도,"),
  (6,"Quiet riverside with cherry trees reflecting in water, petals floating on the surface, slow lateral glide, pastel pink tones, peaceful mood","강물에 비친 분홍빛","꽃은 때가 되면 피어요."),
  (6,"Wooden bench under a blooming tree with petals gathering on it, soft breeze, slow push-in, warm light, nostalgic mood","빈 벤치에 내려앉은 봄","당신의 때도 곧 와요.")],
 "벚꽃이 흩날리는 봄길을 걷는 영상. 봄 감성 힐링.", ["벚꽃","봄","봄풍경","꽃"])

ep("가을-단풍길", "단풍 물든 가을 숲길", "가을이 깊어 가요", "pickle",
 "따뜻한 어쿠스틱 기타와 첼로, 쓸쓸하지만 포근한 분위기",
 [(6,"Forest path covered with red and orange fallen leaves, golden sunlight through maple trees, slow forward dolly along the path, warm autumn mood","단풍이 내려앉은 길","떨어지는 것도 아름다워요."),
  (5,"Close-up of a red maple leaf falling in slow motion with sun flare, shallow depth of field, tranquil mood","나뭇잎 하나가 천천히","놓아 주는 것도 용기예요."),
  (6,"Misty mountain valley full of autumn colors, morning haze, slow drone glide, rich warm tones, serene mood","안개 낀 가을 산","비워야 채워지는 계절,"),
  (6,"Wooden bridge over a calm stream surrounded by autumn leaves, leaves drifting on water, slow pan, cozy mood","낙엽이 흐르는 개울","지금 이대로도 충분해요.")],
 "단풍 가득한 가을 숲길과 산책. 가을 감성 영상.", ["가을","단풍","가을풍경","산책"])

ep("겨울-모닥불-캠핑", "눈 속의 모닥불 캠핑", "타닥타닥, 불멍 시간", "codex",
 "모닥불 소리 ASMR와 낮은 어쿠스틱 기타, 포근한 분위기",
 [(6,"Campfire burning in a snowy clearing at night, orange sparks rising, tent glowing in the background, slow push-in, warm cinematic contrast with blue snow, cozy mood","눈 속의 모닥불","타오르는 불을 보면,"),
  (6,"Close-up of crackling firewood with glowing embers, sparks flying upward, shallow depth of field, hypnotic mood","타닥타닥","마음도 따뜻해져요."),
  (6,"Glowing orange tent in a snowy pine forest at night, snowflakes drifting, slow lateral glide, peaceful mood","따뜻한 텐트 불빛","추운 밤에도 온기는 있어요."),
  (6,"Starry sky above snowy pines, smoke from fire drifting upward, slow tilt up to the stars, quiet awe mood","별빛 아래에서","오늘도 편히 쉬어요.")],
 "눈 내린 겨울 캠핑장의 모닥불. 불멍 힐링 영상.", ["불멍","모닥불","겨울캠핑","캠핑"])

ep("여름밤-반딧불", "여름밤 반딧불이 숲", "작은 빛들이 반짝여요", "pickle",
 "몽환적인 오르골과 신스 패드, 여름밤 풀벌레 소리",
 [(6,"Dark summer meadow at night with hundreds of fireflies glowing yellow-green, tall grass swaying, slow forward glide low to the ground, magical mood","반딧불이 날아올라요","작은 빛도 어둠을 밝혀요."),
  (6,"Close-up of a firefly resting on a blade of grass glowing softly, macro bokeh, shallow depth of field, gentle mood","풀잎 위의 작은 빛","당신도 그런 빛이에요."),
  (6,"Forest edge at night with fireflies among trees, faint blue moonlight, slow lateral drift, dreamy mood","별처럼 흩어진 불빛","보이지 않아도 빛나고 있어요."),
  (6,"Wide shot of meadow and a starry sky, fireflies rising, slow tilt up, peaceful mood","여름밤의 선물","오늘 밤은 편히 자요.")],
 "여름밤 반딧불이 가득한 숲과 초원. 감성 힐링 영상.", ["반딧불","여름밤","여름","숲"])

ep("안개-낀-아침-산", "안개 낀 아침 산", "아침 안개 속으로", "codex",
 "차분한 앰비언트 피아노와 새소리, 고요한 아침 분위기",
 [(7,"Mountain ridges layered in morning fog, sunrise glow between peaks, slow drone push forward, serene mood","안개 속 산등성이","보이지 않아도 길은 있어요."),
  (6,"Misty pine forest with soft god rays, drifting fog, slow dolly forward, ethereal mood","빛이 스며드는 숲","천천히 걸으면 돼요."),
  (6,"Dewdrops on spider web in morning light, macro, shallow depth of field, calm mood","이슬 맺힌 거미줄","작은 것에도 아침이 와요."),
  (6,"Sea of clouds below a mountaintop at sunrise, golden light, slow tilt up, hopeful mood","구름 위의 아침","오늘도 좋은 하루예요.")],
 "안개 낀 아침의 산과 구름바다. 아침 힐링 영상.", ["안개","아침","산","구름바다"])

ep("별-가득-밤하늘-텐트", "별 가득한 밤하늘 아래", "별 보러 갈래요?", "pickle",
 "넓은 공간감의 앰비언트 피아노와 신스, 우주적이고 고요한 분위기",
 [(6,"Small camping tent glowing softly under a vast Milky Way sky, silhouette of mountains, slow push-in, awe mood","별이 쏟아지는 밤","우린 참 작지만,"),
  (6,"Timelapse of stars moving across the sky above pine tree silhouettes, slow tilt, magical mood","흘러가는 별들","그래서 더 소중해요."),
  (6,"Close-up of a lantern on a camping table with dark starry sky behind, warm glow, shallow depth of field, cozy mood","랜턴 하나, 별 하나","오늘 하루도 잘했어요."),
  (6,"Shooting star streaking over a calm lake reflecting stars, slow lateral glide, wonder mood","소원을 빌어요","당신의 밤이 평안하기를.")],
 "별이 가득한 캠핑의 밤. 은하수와 랜턴.", ["별","은하수","캠핑","밤하늘"])

ep("비오는-밤-카페-창가", "비 오는 밤, 불 켜진 카페", "비 오는 밤의 카페", "codex",
 "재즈 피아노와 브러시 드럼, 빗소리, 따뜻한 밤 카페 분위기",
 [(6,"Exterior of a small cafe with warm glowing windows on a rainy night, wet street reflections, no people, slow dolly in, cozy mood","불 켜진 작은 카페","비 오는 밤엔,"),
  (6,"Interior window table with a latte cup, steam rising, rain on the glass, warm bokeh, slow push-in, no people, intimate mood","따뜻한 라떼 한 잔","잠깐 멈춰도 괜찮아요."),
  (6,"Close-up of a vintage record player spinning in a warm cafe, shallow depth of field, nostalgic mood","LP 돌아가는 소리","음악이 위로가 되는 밤,"),
  (6,"Rain falling on the cafe awning with warm light spill, slow tilt, quiet mood","처마 끝 빗방울","내일은 맑을 거예요.")],
 "비 오는 밤 불 켜진 카페 풍경. 재즈와 빗소리.", ["카페","재즈","비오는밤","감성"])

ep("달빛-호수-잠들기전", "달빛 호수, 잠들기 전에", "잠들기 전 1분", "pickle",
 "아주 느린 피아노 솔로, 오르골, 수면 유도 분위기",
 [(7,"Full moon over a still lake, silver reflection stretching across water, mist at the shoreline, slow forward glide, deeply calm mood","달빛이 내려앉은 호수","오늘 밤은 아무 걱정 마요."),
  (7,"Rowboat resting on dark calm water with moonlight, ripples spreading, no people, slow lateral drift, tranquil mood","잔잔한 물결","생각은 물결처럼 가라앉아요."),
  (7,"Moonlit reeds swaying slightly with fireflies, soft blue tone, slow push-in, dreamy mood","달빛 아래 갈대","당신은 충분히 잘했어요."),
  (7,"Clouds drifting across the moon slowly, stars shining, slow tilt up, sleepy mood","잘 자요","좋은 꿈 꿔요.")],
 "달빛 호수를 보며 잠들기 전 마음을 가라앉히는 영상.", ["달빛","호수","숙면","잠들기전"])

ep("눈-내리는-가로등-골목", "눈 내리는 가로등 골목", "첫눈이 내려요", "codex",
 "따뜻한 피아노와 벨 소리, 겨울 감성 캐롤 느낌의 잔잔한 곡",
 [(6,"Quiet narrow alley with vintage street lamps and softly falling snow, warm glow on snowy ground, slow dolly forward, no people, nostalgic mood","가로등 아래 눈","첫눈처럼 설레는 날이 와요."),
  (5,"Close-up of snowflakes falling through a lamp's light, shallow depth of field, slow motion, magical mood","반짝이는 눈송이","차갑지만 포근해요."),
  (6,"Snow covered wooden bench and bare tree in a park at dusk, lamps glowing, slow lateral glide, peaceful mood","눈 덮인 벤치","잠깐 앉아 쉬어 가요."),
  (6,"Window of a small shop with warm lights and snowy glass, slow push-in, no people, cozy mood","따뜻한 창가 불빛","겨울도 따뜻할 수 있어요.")],
 "눈 내리는 가로등 골목 겨울 감성 영상.", ["첫눈","겨울","가로등","눈"])

ep("소나기-뒤-무지개-논길", "소나기 뒤 무지개", "비가 그치면", "pickle",
 "밝고 상쾌한 어쿠스틱 기타와 휘파람, 여름 오후 분위기",
 [(6,"Green rice paddy fields after summer rain, dark clouds clearing, wet leaves sparkling, slow drone glide, fresh mood","소나기가 그친 들판","한바탕 지나가고 나면,"),
  (6,"A vivid rainbow arching over green fields and distant mountains, soft sunlight, slow tilt up, hopeful mood","하늘에 걸린 무지개","꼭 맑은 날이 와요."),
  (5,"Close-up of rain drops on rice leaves glittering in sunlight, macro, shallow depth of field, calm mood","반짝이는 물방울","젖은 만큼 푸르러져요."),
  (6,"Country road with puddles reflecting blue sky, slow dolly forward, peaceful mood","물웅덩이에 비친 하늘","힘든 날 뒤엔 하늘이 있어요.")],
 "소나기 뒤 무지개가 뜬 시골 논길. 상쾌한 힐링 영상.", ["무지개","소나기","여름","시골"])

ep("해질녘-등대", "해질녘 바닷가 등대", "등대가 있는 바다", "codex",
 "잔잔한 어쿠스틱 기타와 바다 소리, 노을 감성",
 [(6,"Lighthouse on a rocky coast at sunset, golden sky, waves crashing softly, slow drone orbit, serene mood","노을 속 등대","길을 잃어도,"),
  (6,"Waves on rocks with golden reflection, slow motion, calm mood","부서지는 파도","불빛은 늘 거기 있어요."),
  (6,"Lighthouse beam turning at dusk over dark blue sea, first stars, slow push-in, mysterious calm mood","어둠을 비추는 빛","당신에게도 등대가 있어요."),
  (6,"Quiet harbor with small boats and warm dock lights at twilight, slow lateral glide, peaceful mood","고요한 항구의 밤","오늘도 돌아올 곳이 있어요.")],
 "해질녘 바닷가 등대의 풍경과 위로 문장.", ["등대","노을","바다","위로"])

ep("책과-차-난롯가", "난롯가의 책 한 권", "오늘은 쉬는 날", "pickle",
 "따뜻한 로파이 피아노와 LP 지직 소리, 포근한 실내 분위기",
 [(6,"Cozy living room with a crackling fireplace, armchair with a wool blanket and an open book, warm amber light, slow push-in, no people, comforting mood","난롯가의 오후","오늘은 쉬어도 돼요."),
  (6,"Close-up of a teacup with steam, book pages turning gently from a breeze, shallow depth of field, soft light, calm mood","따뜻한 차와 책","아무것도 증명하지 않아도 돼요."),
  (6,"Cat-sized empty cushion near window with snow outside, soft light, slow lateral drift, no people, peaceful mood","창밖엔 눈이 와요","느린 하루도 좋은 하루예요."),
  (6,"Flames flicker in the fireplace, close up, shallow depth of field, hypnotic mood","타오르는 불꽃","마음이 따뜻해졌나요?")],
 "난롯가에서 책과 차 한 잔. 겨울 실내 힐링 영상.", ["난로","책","차","휴식"])

ep("새벽-안개-강가-일출", "안개 낀 강가의 일출", "해가 뜨는 소리", "codex",
 "새소리가 섞인 서정적인 첼로와 피아노, 맑은 아침 분위기",
 [(6,"Misty river at dawn with silhouettes of trees, soft pink and gold sky, slow drone forward glide, serene mood","안개 낀 강가","새로운 하루가 열려요."),
  (6,"Sun rising behind fog above the river, god rays across the water, slow tilt up, hopeful mood","떠오르는 해","어제의 걱정은 두고 와요."),
  (6,"Reeds with dew in golden light, close up, shallow depth of field, calm mood","이슬 맺힌 갈대","오늘의 나는 오늘의 몫만큼만."),
  (6,"Flock of birds flying over the glowing river, slow lateral pan, peaceful mood","날아오르는 새들","당신도 날아오를 거예요.")],
 "안개 낀 강가의 일출. 아침을 여는 힐링 영상.", ["일출","강","안개","아침"])

ep("하루-마무리-옥상-별", "하루 마무리, 별이 뜨는 옥상", "오늘의 마지막 문장", "둘다",
 "차분한 피아노와 스트링의 여운 있는 곡, 밤 감성",
 [(6,"City rooftop at dusk with string lights and empty chairs, skyline glowing, slow dolly forward, no people, calm mood","하루가 저무는 옥상","오늘 하루도 고생했어요."),
  (6,"Skyline turning from orange to deep blue, windows lighting up, slow tilt up, serene mood","불이 하나둘 켜져요","못한 일보다 해낸 일을 기억해요."),
  (6,"Close-up of string lights bokeh in the night, soft glow, shallow depth of field, dreamy mood","반짝이는 작은 불빛들","당신은 이미 충분히 괜찮은 사람이에요."),
  (6,"Starry night sky above the city, slow tilt up, quiet awe mood","별이 뜨는 밤","내일의 당신에게 좋은 일만 있기를."),
  (6,"Wide night skyline, slow pull-back, peaceful mood","편안한 밤 되세요","잘 자요, 수고했어요.")],
 "하루를 마무리하며 읽는 위로 문장 영상.", ["위로","명언","하루마무리","굿나잇"])

os.makedirs(OUT, exist_ok=True)
rows = []
for i,(slug,title,hook,target,music,scenes,desc,tags) in enumerate(E,1):
    assert len(E)==20
    tot = sum(s[0] for s in scenes); assert 20<=tot<=40 and 4<=len(scenes)<=6,(slug,tot)
    for s in scenes: assert len(s[2])<=20,(slug,s[2])
    d = {"title":title,"hook":hook,"category":"감성풍경","target":target,"music":music,
         "scenes":[{"seconds":s,"prompt":p+SUF,"caption":c,"narration":n} for s,p,c,n in scenes],
         "description":desc+" #감성풍경 #힐링 #shorts","hashtags":["#"+t for t in BASE+tags]}
    fn = f"{i:02d}-{slug}.json"
    json.dump(d, open(os.path.join(OUT,fn),"w",encoding="utf-8"), ensure_ascii=False, indent=2)
    rows.append(f"| {i:02d} | {title} | {desc.split('.')[0]} | {tot}초 | {target} |")
open(os.path.join(OUT,"00-목록.md"),"w",encoding="utf-8").write("# 감성풍경 쇼츠 20편 목록\n\n| 번호 | 제목 | 한 줄 요약 | 길이 | 대상 |\n|---|---|---|---|---|\n"+"\n".join(rows)+"\n")
print(len(E))
