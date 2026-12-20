import streamlit as st
hide_style = """
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
</style>
"""
st.markdown(hide_style, unsafe_allow_html=True)
from PIL import Image

st.set_page_config(page_title="For Mamu Jan❤️", page_icon="💐")

st.markdown("""
<style>
.stApp { background-color: #FFC0CB !important; }
.stApp > header { background-color: #FFC0CB !important; }
h1 { color: #C2185B !important; text-align: center; }
h2, h3 { color: #AD1457 !important; text-align: center; }
p { text-align: center; font-size: 18px; color: #4A0E2E; }
.stButton > button { background-color: #FF2E63; color: white; border-radius: 50px; padding: 12px 28px; font-size: 18px; font-weight: bold; border: none; width: 100%; }
.pink-box { background-color: #FFDDE6; padding: 20px; border-radius: 20px; border: 2px dashed #FF2E63; margin: 15px 0px; text-align: center; }
.white-box { background-color: #FFF5F7; padding: 20px; border-radius: 20px; margin: 15px 0px; text-align: center; }
</style>
""", unsafe_allow_html=True)

if "opened" not in st.session_state:
    st.session_state.opened = False

if not st.session_state.opened:
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown("### 🍒 🎀 🍒")
    st.markdown("# Thank_You")
    st.markdown("##  Sir G ❣️")
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("# 🍒🍒🍒🍒🍒🍒")
    st.markdown("###👩‍🎓👩‍🎓👩‍🎓👩‍🎓👩‍🎓👩‍🎓👩‍🎓")
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("**SURPRISE FOR YOU...**")
    if st.button("👇 Tap To Open 👇"):
       st.session_state.opened = True
       st.rerun()
       st.markdown("")
       st.markdown("From Your Niece✨️")
    
    
else:
       st.markdown("### 🌎🌻🌻🌸⚘️⚘️")
       st.title("For You, Just Because🫀")
       st.markdown("**My Supporter🙌, My Gardian🫶**")
       st.markdown("### ✨ Love you Mamu✨")

       st.markdown('<div class="white-box">', unsafe_allow_html=True)
       st.markdown("""
       *Dear Mamu,*

       Today, as I stand here as a graduate, my heart is overflowing with gratitude, and there is only one person I want to thank from the depths of my soul — YOU! 🎓✨

       You were not just my Mamu, you were my guardian, my protector, my biggest supporter, and my safest place in this whole world. 🌍💖 When life felt heavy and the road felt impossible, you held my hand and never let me feel alone for even a single second. You stood beside me like a strong wall, and because of your endless love and sacrifices, I was able to complete my graduation.

       I know very well how much you have done for me financially and emotionally. You never complained, you never made me feel like a burden, you just kept giving and giving with a smile on your face. 🥺🙏 Your support was not just money, it was hope, it was courage, it was the belief that "Muna, you can do it!"

       Mamu, you are the reason behind my success. Every degree, every achievement, every dream that came true today — it has your name written on it in golden letters. ✨🏆 You filled the empty spaces of my life with so much love that I never felt incomplete.

       I promise you, I will make you proud every single day of my life. I will never forget what you did for me. Thank you for being my father figure, my best friend, my guardian angel, and the most beautiful blessing of my life. 🤍

       I love you so much, Mamu! You are my hero, today, tomorrow, and forever! 🦸‍♂️💐❤️

      *With all my love and respect,*
      *Your Niece* 🩷✨️
      
       """)
       st.markdown('</div>', unsafe_allow_html=True)

       st.markdown('<div class="pink-box">', unsafe_allow_html=True)
       st.markdown("### Texts That gives me Courage🫶🌏")
       st.markdown("""
       **"beti thanda dhood pee kar so jao✨️🫶"** 😴
    
       **"tension q leti ho betii "**🫀

       **"beti main sb sambhal ln ga"** 📵💪

       **"Allah sb khair karain gy mera beta"** 🌎🫶

       **"Darood pak parho dill ko sakon mily ga"** ✨️🫀

       **"Kaam kar raha, free ho kar call back karta"** 💼🥰

       **"Call?"** 📞

        """)
       st.markdown('</div>', unsafe_allow_html=True)
       st.markdown('<div class="pink-box">', unsafe_allow_html=True)
       st.markdown("### Texts That Show how I share my problems  🙈💕")
       st.markdown("""
       **"Mamu aj chachu ny dant diya "** 😤
    

       **"Mujhe kch passy chaey thy mamu"** 🙊

       **"mamu mujy assignment karnii haii ap kar dain naw "** 😡

       **"mamu ya check kar dain thk bani haii"** 🥺
    
       """)
       st.markdown('</div>', unsafe_allow_html=True)
       st.markdown('<div class="white-box">', unsafe_allow_html=True)
       st.markdown("""
       I know, I am a little childish sometimes. Thori si ziddi, thori si dramatic. Lekin ye sab isliye hai kyunki ap mere liye important ho. 🫠❤️
       Thank you for handling my childish side with so much patience. Ap gussa nahi karte, . Aur isi liye ap mera bht khayal karty  ho. 🫶

       I will choose you in every new version too. 🔄❤️
       I only trust you, i know in every phase of life you always stand with me. 🫶🌎
       You never let me down. And forever you take a good decision for my best life✨️

       """)
       st.markdown('</div>', unsafe_allow_html=True)
       if st.button("🎁 Tap Here - Surprise Hai"):
          st.markdown("""
       <style>
       @keyframes fall {
          0% { transform: translateY(-100px) rotate(0deg); opacity: 1; }
          100% { transform: translateY(600px) rotate(360deg); opacity: 0; }
       }
      .heart { position: fixed; top: -50px; font-size: 35px; animation: fall 3s linear infinite; z-index: 9999; }
      </style>
      <div class="heart" style="left:10%">💖</div>
      <div class="heart" style="left:25%; animation-delay:0.5s">💗</div>
      <div class="heart" style="left:40%; animation-delay:1s">💕</div>
      <div class="heart" style="left:55%; animation-delay:0.2s">💖</div>
      <div class="heart" style="left:70%; animation-delay:0.8s">💗</div>
      <div class="heart" style="left:85%; animation-delay:0.4s">💕</div>
      <div class="heart" style="left:50%; animation-delay:1.2s">❤️</div>
      """, unsafe_allow_html=True) 
        
          st.audio("alfaaz.mp3", autoplay=True)
    

          st.markdown("### 🎵 Alfaaz - For Mamu💖")
          try:
            img = Image.open("mamu.jpg")
            st.image(img, caption="Our Fav Moment ✨️👩‍🎓", width=300)
          except:
            st.write("")
            st.success("Thank-you & Love u Forever! ❤️")
            st.write("From Your Muna👩‍🎓-")
st.markdown("---")
st.markdown("Made with all my love - Muna ❤️")
