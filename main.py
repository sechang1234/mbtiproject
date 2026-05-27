import streamlit as st

# 페이지 설정
st.set_page_config(
    page_title="MBTI 포켓몬 추천기",
    page_icon="⚡",
    layout="centered"
)

# MBTI별 포켓몬 데이터
mbti_pokemon = {
    "INTJ": {
        "pokemon": "뮤츠",
        "emoji": "🧠✨",
        "image": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/150.png",
        "description": "전략적이고 지적인 INTJ에게 어울리는 포켓몬! 강력한 정신력과 카리스마를 지닌 뮤츠는 당신의 깊은 통찰력과 닮았어요. 🔮"
    },
    "INTP": {
        "pokemon": "폴리곤",
        "emoji": "💻🔬",
        "image": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/137.png",
        "description": "논리적이고 분석적인 INTP에게는 데이터로 이루어진 폴리곤이 딱! 끊임없이 탐구하는 당신과 잘 어울려요. 🧪"
    },
    "ENTJ": {
        "pokemon": "리자몽",
        "emoji": "🔥👑",
        "image": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/6.png",
        "description": "리더십 넘치는 ENTJ! 카리스마 있고 강력한 리자몽처럼 당신은 무리를 이끄는 타고난 지도자예요. 🌟"
    },
    "ENTP": {
        "pokemon": "겟핸보숭",
        "emoji": "💡🎭",
        "image": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/424.png",
        "description": "재치 있고 창의적인 ENTP! 장난기 많고 영리한 겟핸보숭이 당신의 매력을 잘 표현해줘요. 🎪"
    },
    "INFJ": {
        "pokemon": "루나아라",
        "emoji": "🌙🦋",
        "image": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/792.png",
        "description": "신비롭고 통찰력 있는 INFJ에게 어울리는 루나아라! 깊은 직관과 따뜻한 마음을 가진 당신과 닮았어요. ✨"
    },
    "INFP": {
        "pokemon": "이브이",
        "emoji": "🌸💖",
        "image": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/133.png",
        "description": "감성적이고 다재다능한 INFP! 무한한 가능성을 가진 이브이처럼 당신의 마음은 따뜻하고 순수해요. 🦊"
    },
    "ENFJ": {
        "pokemon": "푸린",
        "emoji": "🎤💕",
        "image": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/39.png",
        "description": "사람들을 이끄는 따뜻한 ENFJ! 노래로 사람들을 사로잡는 푸린처럼 당신은 매력적인 카리스마를 가졌어요. 🎵"
    },
    "ENFP": {
        "pokemon": "피카츄",
        "emoji": "⚡🌟",
        "image": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/25.png",
        "description": "에너지 넘치고 사랑스러운 ENFP! 모두에게 사랑받는 피카츄처럼 당신은 어디서든 빛나는 존재예요. ✨"
    },
    "ISTJ": {
        "pokemon": "거북왕",
        "emoji": "🛡️📚",
        "image": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/9.png",
        "description": "성실하고 책임감 있는 ISTJ! 든든하고 믿음직한 거북왕처럼 당신은 신뢰할 수 있는 사람이에요. 💪"
    },
    "ISFJ": {
        "pokemon": "치코리타",
        "emoji": "🌿🤗",
        "image": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/152.png",
        "description": "따뜻하고 헌신적인 ISFJ! 부드럽고 다정한 치코리타처럼 당신은 주변을 편안하게 해주는 사람이에요. 🍃"
    },
    "ESTJ": {
        "pokemon": "괴력몬",
        "emoji": "💪📋",
        "image": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/68.png",
        "description": "조직적이고 강한 리더 ESTJ! 강력하고 듬직한 괴력몬처럼 당신은 목표를 향해 돌진하는 추진력을 가졌어요. 🏋️"
    },
    "ESFJ": {
        "pokemon": "해피너스",
        "emoji": "💝🌷",
        "image": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/242.png",
        "description": "사교적이고 배려심 깊은 ESFJ! 모두를 행복하게 해주는 해피너스처럼 당신은 따뜻한 마음의 소유자예요. 🥰"
    },
    "ISTP": {
        "pokemon": "루카리오",
        "emoji": "🥋🔧",
        "image": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/448.png",
        "description": "냉철하고 실용적인 ISTP! 침착하고 강력한 루카리오처럼 당신은 문제 해결에 탁월한 능력을 가졌어요. ⚔️"
    },
    "ISFP": {
        "pokemon": "이상해꽃",
        "emoji": "🌺🎨",
        "image": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/3.png",
        "description": "예술적이고 자유로운 ISFP! 아름답고 평화로운 이상해꽃처럼 당신은 자연스러운 매력을 가진 사람이에요. 🌷"
    },
    "ESTP": {
        "pokemon": "켄타로스",
        "emoji": "🐂💨",
        "image": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/128.png",
        "description": "모험적이고 활동적인 ESTP! 거침없이 달리는 켄타로스처럼 당신은 도전을 즐기는 에너자이저예요. 🏃"
    },
    "ESFP": {
        "pokemon": "라프라스",
        "emoji": "🎉🌊",
        "image": "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/131.png",
        "description": "밝고 사교적인 ESFP! 모두에게 즐거움을 주는 라프라스처럼 당신은 분위기 메이커의 매력을 가졌어요. 🎶"
    }
}

# 커스텀 CSS
st.markdown("""
<style>
    .main-title {
        text-align: center;
        font-size: 3em;
        background: linear-gradient(90deg, #ff6b9d, #feca57, #48dbfb, #ff6b9d);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: bold;
        padding: 20px;
    }
    .sub-title {
        text-align: center;
        font-size: 1.2em;
        color: #666;
        margin-bottom: 30px;
    }
    .result-box {
        background: linear-gradient(135deg, #ffeaa7, #fab1a0);
        padding: 30px;
        border-radius: 20px;
        text-align: center;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        margin: 20px 0;
    }
    .pokemon-name {
        font-size: 2.5em;
        font-weight: bold;
        color: #2d3436;
        margin: 10px 0;
    }
    .description {
        font-size: 1.1em;
        color: #2d3436;
        line-height: 1.6;
        padding: 15px;
        background-color: rgba(255,255,255,0.5);
        border-radius: 15px;
        margin-top: 15px;
    }
    .stButton button {
        background: linear-gradient(90deg, #ff6b9d, #feca57);
        color: white;
        font-size: 1.2em;
        font-weight: bold;
        border-radius: 25px;
        padding: 10px 30px;
        border: none;
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
    }
    .stButton button:hover {
        transform: scale(1.05);
        transition: 0.3s;
    }
</style>
""", unsafe_allow_html=True)

# 타이틀
st.markdown('<div class="main-title">⚡ MBTI 포켓몬 추천기 ⚡</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">🌟 당신의 MBTI에 어울리는 포켓몬을 찾아보세요! 🎮</div>', unsafe_allow_html=True)

st.markdown("---")

# MBTI 선택
st.markdown("### 🔍 당신의 MBTI를 선택해주세요!")

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### 🧭 외향성 / 내향성")
    ei = st.radio("", ["E (외향형) 🌟", "I (내향형) 🌙"], key="ei")
    
    st.markdown("#### 👀 감각 / 직관")
    sn = st.radio("", ["S (감각형) 🔍", "N (직관형) ✨"], key="sn")

with col2:
    st.markdown("#### 💭 사고 / 감정")
    tf = st.radio("", ["T (사고형) 🧠", "F (감정형) 💖"], key="tf")
    
    st.markdown("#### 📅 판단 / 인식")
    jp = st.radio("", ["J (판단형) 📋", "P (인식형) 🎨"], key="jp")

# MBTI 조합
mbti_result = ei[0] + sn[0] + tf[0] + jp[0]

st.markdown("---")

# 추천 버튼
col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
with col_btn2:
    if st.button("🎁 내 포켓몬 찾기! 🎁", use_container_width=True):
        # 폭죽 효과!
        st.balloons()
        st.snow()
        
        pokemon_info = mbti_pokemon[mbti_result]
        
        st.markdown(f"""
        <div class="result-box">
            <div style="font-size: 1.5em;">🎊 당신의 MBTI는 <b>{mbti_result}</b>! 🎊</div>
            <div style="font-size: 2em; margin: 15px 0;">{pokemon_info['emoji']}</div>
            <div class="pokemon-name">{pokemon_info['pokemon']}</div>
        </div>
        """, unsafe_allow_html=True)
        
        # 포켓몬 이미지
        col_img1, col_img2, col_img3 = st.columns([1, 2, 1])
        with col_img2:
            st.image(pokemon_info['image'], use_container_width=True)
        
        st.markdown(f"""
        <div class="description">
            {pokemon_info['description']}
        </div>
        """, unsafe_allow_html=True)
        
        st.success(f"✨ {mbti_result} 트레이너님, {pokemon_info['pokemon']}와 함께 모험을 떠나보세요! 🚀")

st.markdown("---")
st.markdown("<div style='text-align: center; color: #999;'>💫 Made with ❤️ for 당곡고 학생들 💫</div>", unsafe_allow_html=True)
