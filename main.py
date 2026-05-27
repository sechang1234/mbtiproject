import streamlit as st
import requests
import random

# 페이지 설정
st.set_page_config(
    page_title="MBTI 롤 챔피언 추천기",
    page_icon="⚔️",
    layout="centered"
)

# 최신 버전 가져오기
@st.cache_data
def get_latest_version():
    try:
        response = requests.get("https://ddragon.leagueoflegends.com/api/versions.json", timeout=5)
        return response.json()[0]
    except:
        return "14.24.1"  # 기본 버전

# 챔피언 데이터 가져오기 (스킨 정보 포함)
@st.cache_data
def get_champion_data(champ_id, version):
    try:
        url = f"https://ddragon.leagueoflegends.com/cdn/{version}/data/ko_KR/champion/{champ_id}.json"
        response = requests.get(url, timeout=5)
        data = response.json()
        return data['data'][champ_id]
    except:
        return None

VERSION = get_latest_version()

# MBTI별 챔피언 데이터
mbti_champion = {
    "INTJ": {
        "champion": "아지르", "id": "Azir", "emoji": "🏜️👑", "position": "미드라이너",
        "description": "전략적이고 계산적인 INTJ! 모래 병사를 지휘하며 전장을 지배하는 황제 아지르처럼, 당신은 큰 그림을 보며 완벽한 계획을 세우는 마스터마인드예요. 🌪️",
        "quote": "\"나의 군대가 그대를 무릎 꿇리리라.\" ⚡"
    },
    "INTP": {
        "champion": "하이머딩거", "id": "Heimerdinger", "emoji": "🔬💡", "position": "미드/탑",
        "description": "탐구심 가득한 INTP! 끊임없이 발명하고 연구하는 천재 과학자 헤이메르딩거처럼, 당신은 호기심과 분석력으로 무장한 진정한 학자예요. 🧪",
        "quote": "\"과학의 승리다!\" 🎓"
    },
    "ENTJ": {
        "champion": "스웨인", "id": "Swain", "emoji": "🦅👔", "position": "미드/서폿",
        "description": "타고난 지휘관 ENTJ! 녹서스의 대장군 스웨인처럼, 당신은 카리스마와 전략으로 모두를 이끄는 진정한 리더예요. 👑",
        "quote": "\"승리는 의지의 문제다.\" ⚔️"
    },
    "ENTP": {
        "champion": "에코", "id": "Ekko", "emoji": "⏰✨", "position": "미드/정글",
        "description": "혁신적이고 재치 있는 ENTP! 시간을 조작하는 천재 발명가 에코처럼, 당신은 창의적인 아이디어로 세상을 놀라게 하는 사람이에요. 💫",
        "quote": "\"시간은 내 편이지.\" 🌀"
    },
    "INFJ": {
        "champion": "소라카", "id": "Soraka", "emoji": "🌙⭐", "position": "서포터",
        "description": "신비롭고 헌신적인 INFJ! 별의 아이 소라카처럼, 당신은 깊은 통찰력과 따뜻한 마음으로 사람들을 치유하는 영혼이에요. 💫",
        "quote": "\"별빛이 너를 인도하리라.\" 🌟"
    },
    "INFP": {
        "champion": "유미", "id": "Yuumi", "emoji": "🐱📖", "position": "서포터",
        "description": "감성적이고 순수한 INFP! 마법의 책과 함께 모험하는 유미처럼, 당신은 풍부한 상상력과 따뜻한 마음을 가진 몽상가예요. 💕",
        "quote": "\"북이! 어디 가는 거야?\" 📚"
    },
    "ENFJ": {
        "champion": "라칸", "id": "Rakan", "emoji": "🦚💖", "position": "서포터",
        "description": "매력적이고 사교적인 ENFJ! 화려한 매혹의 무희 라칸처럼, 당신은 사람들의 마음을 사로잡는 카리스마의 소유자예요. ✨",
        "quote": "\"춤추는 것보다 멋진 건 없지!\" 💃"
    },
    "ENFP": {
        "champion": "징크스", "id": "Jinx", "emoji": "💣🎀", "position": "원거리딜러",
        "description": "자유분방하고 에너지 넘치는 ENFP! 폭발적인 매력의 징크스처럼, 당신은 어디서든 빛나는 분위기 메이커이자 자유로운 영혼이에요. 🎆",
        "quote": "\"재미 좀 볼까~?\" 💥"
    },
    "ISTJ": {
        "champion": "가렌", "id": "Garen", "emoji": "🛡️⚔️", "position": "탑라이너",
        "description": "정의롭고 성실한 ISTJ! 데마시아의 정의 가렌처럼, 당신은 원칙을 지키며 묵묵히 자신의 길을 걷는 신뢰의 아이콘이에요. 💪",
        "quote": "\"데마시아!!!\" 🦁"
    },
    "ISFJ": {
        "champion": "나미", "id": "Nami", "emoji": "🌊💙", "position": "서포터",
        "description": "배려심 깊고 따뜻한 ISFJ! 바다의 부름 나미처럼, 당신은 동료를 보호하며 헌신적으로 돕는 든든한 수호자예요. 🐚",
        "quote": "\"파도가 모든 것을 정화하리라.\" 🌊"
    },
    "ESTJ": {
        "champion": "다리우스", "id": "Darius", "emoji": "🪓👊", "position": "탑라이너",
        "description": "강력한 리더십의 ESTJ! 녹서스의 손 다리우스처럼, 당신은 강한 의지와 추진력으로 목표를 달성하는 진정한 챔피언이에요. 🔥",
        "quote": "\"녹서스를 위하여!\" ⚔️"
    },
    "ESFJ": {
        "champion": "럭스", "id": "Lux", "emoji": "✨💛", "position": "미드/서폿",
        "description": "밝고 사교적인 ESFJ! 광명의 아가씨 럭스처럼, 당신은 주변을 환하게 비추며 모두에게 사랑받는 매력적인 사람이에요. 🌟",
        "quote": "\"빛이 모든 것을 밝히리라!\" ☀️"
    },
    "ISTP": {
        "champion": "제드", "id": "Zed", "emoji": "🥷⚡", "position": "미드라이너",
        "description": "냉철하고 실용적인 ISTP! 그림자의 주인 제드처럼, 당신은 침착함과 빠른 판단력으로 어떤 상황도 해결하는 능력자예요. 🗡️",
        "quote": "\"그림자는 거짓말하지 않는다.\" 🌑"
    },
    "ISFP": {
        "champion": "아리", "id": "Ahri", "emoji": "🦊💗", "position": "미드라이너",
        "description": "예술적이고 감성적인 ISFP! 우아하고 신비로운 구미호 아리처럼, 당신은 자신만의 매력으로 사람들을 사로잡는 자유로운 영혼이에요. 💖",
        "quote": "\"내 매력에 빠져봐~\" 🌸"
    },
    "ESTP": {
        "champion": "이즈리얼", "id": "Ezreal", "emoji": "🏹💥", "position": "원거리딜러",
        "description": "모험심 가득한 ESTP! 무모한 탐험가 이즈리얼처럼, 당신은 도전을 즐기며 어디든 떠날 준비가 된 자유로운 모험가예요. 🌟",
        "quote": "\"내가 진짜 이즈리얼이라니까!\" ⚡"
    },
    "ESFP": {
        "champion": "소나", "id": "Sona", "emoji": "🎉🎵", "position": "서포터",
        "description": "흥 많고 사랑스러운 ESFP! 음악의 명인 소나처럼, 당신은 어디서든 분위기를 띄우고 즐거움을 선사하는 파티의 주인공이에요. 🎶",
        "quote": "\"♪ ♫ ♪ ♫\" 🎶"
    }
}

# 커스텀 CSS
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #fff5f7 0%, #fef3e7 50%, #fffbe6 100%);
    }
    .main-title {
        text-align: center;
        font-size: 3em;
        background: linear-gradient(90deg, #ff6b9d, #ffa502, #ff6348);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: bold;
        padding: 20px;
    }
    .sub-title {
        text-align: center;
        font-size: 1.3em;
        color: #5f3dc4;
        margin-bottom: 30px;
        font-weight: 600;
    }
    .result-box {
        background: linear-gradient(135deg, #ffffff, #fff9e6);
        padding: 30px;
        border-radius: 25px;
        text-align: center;
        box-shadow: 0 10px 40px rgba(255, 107, 157, 0.25);
        margin: 20px 0;
        border: 3px solid #ffd93d;
    }
    .champion-name {
        font-size: 3em;
        font-weight: bold;
        background: linear-gradient(90deg, #ff6b9d, #ffa502);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 15px 0;
    }
    .position-badge {
        display: inline-block;
        background: linear-gradient(90deg, #ffa502, #ff6348);
        color: white;
        padding: 8px 25px;
        border-radius: 20px;
        font-weight: bold;
        margin: 10px 0;
        font-size: 1.1em;
        box-shadow: 0 4px 10px rgba(255, 165, 2, 0.3);
    }
    .description {
        font-size: 1.15em;
        color: #2d3436;
        line-height: 1.8;
        padding: 20px;
        background-color: #ffffff;
        border-radius: 15px;
        margin-top: 15px;
        border-left: 5px solid #ff6b9d;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
    }
    .quote {
        font-style: italic;
        color: #ff6348;
        font-size: 1.25em;
        margin-top: 15px;
        padding: 10px;
        font-weight: 600;
    }
    .gallery-title {
        text-align: center;
        font-size: 1.8em;
        color: #5f3dc4;
        font-weight: bold;
        margin: 30px 0 15px 0;
    }
    .skin-caption {
        text-align: center;
        color: #5f3dc4;
        font-weight: bold;
        margin-top: 5px;
        font-size: 1em;
    }
    .stButton button {
        background: linear-gradient(90deg, #ff6b9d, #ffa502);
        color: white;
        font-size: 1.3em;
        font-weight: bold;
        border-radius: 25px;
        padding: 12px 35px;
        border: none;
        box-shadow: 0 5px 20px rgba(255, 107, 157, 0.4);
    }
    .stButton button:hover {
        transform: scale(1.08);
        transition: 0.3s;
        box-shadow: 0 8px 25px rgba(255, 107, 157, 0.6);
    }
    h3 {
        color: #5f3dc4 !important;
        font-weight: bold;
    }
    h4 {
        color: #2d3436 !important;
    }
    .stRadio label {
        color: #2d3436 !important;
        font-weight: 500;
    }
    .stRadio > div {
        background-color: #ffffff;
        padding: 10px;
        border-radius: 15px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    }
    img {
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.15);
    }
    hr {
        border-color: #ffd93d !important;
        border-width: 2px !important;
    }
</style>
""", unsafe_allow_html=True)

# 타이틀
st.markdown('<div class="main-title">⚔️ MBTI 롤 챔피언 추천기 ⚔️</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">🏆 소환사여, 그대의 운명의 챔피언을 만나보세요! 🌟</div>', unsafe_allow_html=True)

st.markdown("---")

# MBTI 선택
st.markdown("### 🔮 그대의 MBTI를 선택하라, 소환사여!")

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### ⚡ 외향성 / 내향성")
    ei = st.radio(" ", ["E (외향형) 🔥", "I (내향형) 🌙"], key="ei")
    
    st.markdown("#### 👁️ 감각 / 직관")
    sn = st.radio(" ", ["S (감각형) 🎯", "N (직관형) ✨"], key="sn")

with col2:
    st.markdown("#### 🧠 사고 / 감정")
    tf = st.radio(" ", ["T (사고형) ⚙️", "F (감정형) 💖"], key="tf")
    
    st.markdown("#### 📜 판단 / 인식")
    jp = st.radio(" ", ["J (판단형) 🗡️", "P (인식형) 🎨"], key="jp")

# MBTI 조합
mbti_result = ei[0] + sn[0] + tf[0] + jp[0]

st.markdown("---")

# 추천 버튼
col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
with col_btn2:
    summon_clicked = st.button("⚔️ 내 챔피언 소환하기! ⚔️", use_container_width=True)

if summon_clicked:
    # 폭죽 효과!
    st.balloons()
    st.snow()
    
    champion_info = mbti_champion[mbti_result]
    champ_id = champion_info['id']
    
    # 🏆 결과 박스
    st.markdown(f"""
    <div class="result-box">
        <div style="font-size: 1.5em; color: #2d3436;">🎊 소환사님의 MBTI는 <b style="color:#ff6b9d;">{mbti_result}</b>! 🎊</div>
        <div style="font-size: 2.5em; margin: 15px 0;">{champion_info['emoji']}</div>
        <div class="champion-name">{champion_info['champion']}</div>
        <div class="position-badge">📍 {champion_info['position']}</div>
    </div>
    """, unsafe_allow_html=True)
    
    # 🎨 메인 스플래시 아트
    st.markdown('<div class="gallery-title">🌟 운명의 챔피언 등장! 🌟</div>', unsafe_allow_html=True)
    main_splash = f"https://ddragon.leagueoflegends.com/cdn/img/champion/splash/{champ_id}_0.jpg"
    st.image(main_splash, use_container_width=True)
    
    # 💬 설명과 명대사
    st.markdown(f"""
    <div class="description">
        {champion_info['description']}
        <div class="quote">{champion_info['quote']}</div>
    </div>
    """, unsafe_allow_html=True)
    
    # 🖼️ 실제 챔피언 데이터에서 스킨 정보 가져오기
    with st.spinner("🎨 챔피언의 스킨 정보를 불러오는 중..."):
        champ_data = get_champion_data(champ_id, VERSION)
    
    if champ_data and 'skins' in champ_data:
        skins = champ_data['skins']
        
        # 기본 스킨 제외하고 실제 존재하는 스킨만 추출
        available_skins = [s for s in skins if s['num'] != 0]
        
        if len(available_skins) > 0:
            # 🖼️ 스킨 갤러리
            st.markdown('<div class="gallery-title">🎨 챔피언 스킨 갤러리 🎨</div>', unsafe_allow_html=True)
            
            # 최대 3개 랜덤 선택
            num_skins = min(3, len(available_skins))
            selected_skins = random.sample(available_skins, num_skins)
            
            cols = st.columns(num_skins)
            
            for col, skin in zip(cols, selected_skins):
                with col:
                    skin_num = skin['num']
                    skin_name = skin['name'] if skin['name'] != 'default' else '기본 스킨'
                    # 세로형 로딩 이미지 사용
                    loading_url = f"https://ddragon.leagueoflegends.com/cdn/img/champion/loading/{champ_id}_{skin_num}.jpg"
                    st.image(loading_url, use_container_width=True)
                    st.markdown(f'<div class="skin-caption">✨ {skin_name}</div>', unsafe_allow_html=True)
            
            # 🎬 시네마틱 스플래시 아트 (랜덤 스킨)
            st.markdown('<div class="gallery-title">🎬 시네마틱 스플래시 아트 🎬</div>', unsafe_allow_html=True)
            random_skin = random.choice(available_skins)
            cinematic_url = f"https://ddragon.leagueoflegends.com/cdn/img/champion/splash/{champ_id}_{random_skin['num']}.jpg"
            st.image(cinematic_url, use_container_width=True)
            st.markdown(f'<div class="skin-caption" style="font-size:1.2em;">🌟 {random_skin["name"]} 🌟</div>', unsafe_allow_html=True)
    else:
        st.warning("⚠️ 스킨 정보를 가져오는데 실패했어요. 새로고침을 해보세요!")
    
    st.success(f"🏆 {mbti_result} 소환사님, **{champion_info['champion']}**과(와) 함께 협곡을 정복하세요! 🌟 GLHF! 🎮")
    
    st.markdown("---")
    st.markdown("<div style='text-align: center; color: #ff6b9d; font-size: 1.2em; font-weight: bold;'>⚡ 승리의 여신이 그대와 함께하기를! ⚡</div>", unsafe_allow_html=True)

st.markdown("---")
st.markdown("<div style='text-align: center; color: #868e96;'>🎮 Made with ❤️ for 당곡고 소환사들 🎮</div>", unsafe_allow_html=True)
