import os, json
from datetime import datetime
import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
st.set_page_config(page_title="SoundMind", page_icon="🎧", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono&family=Manrope:wght@400;500;600;700;800&display=swap');
.stApp{background:radial-gradient(circle at 75% 0%,#241a3a 0,#0b0c12 42%);color:#f2f0fa}
html,body,[class*="css"]{font-family:Manrope,sans-serif}
.block-container{padding-top:2rem;max-width:1150px}
section[data-testid="stSidebar"]{background:#10121c;border-right:1px solid #2d3042}
.smallcaps{color:#b49aff;font-family:'DM Mono',monospace;font-size:.72rem;letter-spacing:.15em;text-transform:uppercase}
.hero,.panel,.metric{background:#151725;border:1px solid #303247;border-radius:18px;padding:1.2rem;margin-bottom:1rem}
.hero{background:linear-gradient(120deg,#292044,#151725 70%)}
.stTextInput input,.stTextArea textarea{background:#10121c!important;color:#f2f0fa!important;border-color:#383b50!important}
div[data-testid="stButton"]>button{background:linear-gradient(90deg,#8b5cf6,#c084fc);color:#100d19;border:0;border-radius:11px;font-weight:800}
hr{border-color:#303247}
</style>
""", unsafe_allow_html=True)

if "entries" not in st.session_state: st.session_state.entries=[]
if "feedback" not in st.session_state: st.session_state.feedback=[]
if "explorer_response" not in st.session_state: st.session_state.explorer_response=""

def ai_reply(prompt):
    key=os.getenv("OPENAI_API_KEY","").strip()
    if not key: raise RuntimeError("Add OPENAI_API_KEY to your .env file, then restart SoundMind.")
    client=OpenAI(api_key=key)
    model=os.getenv("OPENAI_MODEL","gpt-6.3-astra")
    instructions="""You are SoundMind, a human-first songwriting mentor. Never write, complete,
    rewrite, or generate lyrics, melodies, chord progressions, or finished songs. Do not imitate
    named artists. You may reflect themes in the user's own text, point out vivid or unclear
    areas, offer high-level craft observations, and ask reflective questions. If asked to write
    lyrics, explain that this tool protects the user's own voice and ask one useful question.
    Be warm, concise, and never claim to have human feelings or lived experiences."""
    r=client.responses.create(model=model,instructions=instructions,input=prompt)
    return r.output_text.strip()

with st.sidebar:
    st.markdown("<div class='smallcaps'>Human-first creative studio</div>",unsafe_allow_html=True)
    st.title("🎧 SoundMind")
    st.caption("Your story. Your sound. Your words.")
    page=st.radio("STUDIO",["Home","Emotion Explorer","Songwriting Journal","Creative Assistant","My Ideas","Progress"])
    st.divider()
    st.markdown("**THE SOUND MINDSET**")
    st.caption("AI should help you discover your creativity — not replace it.")
    if os.getenv("OPENAI_API_KEY","").strip(): st.success("API key detected")
    else: st.warning("Add your API key to enable AI")

st.markdown("<div class='smallcaps'>A space to think, feel, and create</div>",unsafe_allow_html=True)
st.title("Make room for your own voice.")
st.write("A songwriting companion that asks better questions instead of writing your music for you.")

if page=="Home":
    st.markdown("""<div class='hero'><div class='smallcaps'>Welcome to your creative space</div>
    <h2>Your feelings are the starting point.</h2><p>SoundMind helps turn personal experiences into original songwriting ideas.
    No auto-generated songs. No replacing your voice. Just thoughtful prompts and room to experiment.</p></div>""",unsafe_allow_html=True)
    a,b,c=st.columns(3)
    for col,num,title,desc in [(a,"01 / EXPLORE","Find the feeling","Unpack the memory behind an emotion."),(b,"02 / CREATE","Write it yourself","Collect your own lyrics and song ideas."),(c,"03 / REFLECT","Grow your sound","Get feedback without handing over the work.")]:
        with col: st.markdown(f"<div class='metric'><div class='smallcaps'>{num}</div><h3>{title}</h3><p>{desc}</p></div>",unsafe_allow_html=True)
    st.info("Choose a tool from the Studio menu on the left to begin.")

elif page=="Emotion Explorer":
    st.header("Emotion Explorer")
    st.write("Start with what is real for you. There are no right answers.")
    emotion=st.selectbox("What feeling is closest to where you are right now?",["Nostalgic","Heartbroken","Hopeful","Restless","Peaceful","Frustrated","Lonely","Excited","Uncertain","Other"])
    memory=st.text_area("What moment, memory, person, or situation connects to this feeling?",height=140,placeholder="Write freely. A few rough sentences are enough.")
    sensory=st.text_area("If this moment had a sound, texture, place, or image, what would it be?",height=100)
    if st.button("Give me reflection prompts",use_container_width=True):
        if not memory.strip(): st.warning("Add a little context first.")
        else:
            p=f"Emotion: {emotion}\\nPersonal context: {memory}\\nSensory associations: {sensory}\\nReflect back 1-2 themes, then ask exactly two open-ended questions for songwriting. Do not write lyrics, titles, melodies, or chords."
            with st.spinner("Thinking of questions..."):
                try: st.session_state.explorer_response=ai_reply(p)
                except Exception as e: st.error(str(e))
    if st.session_state.explorer_response:
        st.markdown("<div class='panel'><h3>A place to start</h3></div>",unsafe_allow_html=True)
        st.write(st.session_state.explorer_response)
    if st.button("Save this reflection as a journal starting point"):
        st.session_state.journal_seed=f"Emotion: {emotion}\\nExperience: {memory}\\nSensory details: {sensory}"
        st.success("Reflection ready. Open Songwriting Journal.")

elif page=="Songwriting Journal":
    st.header("Songwriting Journal")
    st.write("Capture the rough version. You can refine it later.")
    title=st.text_input("Working title",placeholder="A phrase, image, or temporary name")
    emotion=st.selectbox("Main emotion",["Nostalgic","Heartbroken","Hopeful","Restless","Peaceful","Frustrated","Lonely","Excited","Uncertain","Other"],key="journal_emotion")
    seed=st.session_state.pop("journal_seed","")
    story=st.text_area("What are you trying to express?",value=seed,height=120)
    lyrics=st.text_area("Your lyrics / fragments / notes",height=210,placeholder="Your words, your story...")
    if st.button("Save this idea",use_container_width=True):
        if not story.strip() and not lyrics.strip(): st.warning("Add a thought or lyric fragment first.")
        else:
            st.session_state.entries.append({"title":title.strip() or "Untitled idea","emotion":emotion,"story":story,"lyrics":lyrics,"created":datetime.now().strftime("%Y-%m-%d %H:%M")})
            st.success("Saved to My Ideas for this session.")
    st.caption("Entries stay in this browser session. Download them from My Ideas before closing.")

elif page=="Creative Assistant":
    st.header("Creative Assistant")
    st.write("Get feedback on something you have already written. SoundMind will not rewrite it.")
    draft=st.text_area("Paste a lyric fragment, song idea, or describe your creative block",height=190)
    focus=st.selectbox("What kind of feedback would help?",["Emotional clarity","Imagery and specificity","Story and perspective","What feels strongest","Getting unstuck"])
    if st.button("Ask SoundMind",use_container_width=True):
        if not draft.strip(): st.warning("Share a few of your own words first.")
        else:
            p=f"Feedback focus: {focus}\\nUser's own draft/context:\\n{draft}\\nGive concise feedback: identify one distinctive strength, one area to explore, and ask one useful question. Do not rewrite or generate lyrics."
            with st.spinner("Considering your idea..."):
                try:
                    answer=ai_reply(p)
                    st.session_state.feedback.append({"draft":draft,"focus":focus,"answer":answer,"created":datetime.now().strftime("%Y-%m-%d %H:%M")})
                    st.session_state.latest_feedback=answer
                except Exception as e: st.error(str(e))
    if st.session_state.get("latest_feedback"):
        st.markdown("<div class='panel'><h3>SoundMind's feedback</h3></div>",unsafe_allow_html=True)
        st.write(st.session_state.latest_feedback)

elif page=="My Ideas":
    st.header("My Ideas")
    if not st.session_state.entries: st.info("No saved ideas yet. Start in Songwriting Journal.")
    else:
        for e in reversed(st.session_state.entries):
            with st.expander(f"{e['title']} · {e['emotion']} · {e['created']}"):
                st.markdown("**What I wanted to express**")
                st.write(e["story"] or "—")
                st.markdown("**My words and notes**")
                st.write(e["lyrics"] or "—")
        st.download_button("Download ideas (JSON)",json.dumps(st.session_state.entries,indent=2,ensure_ascii=False),"soundmind_ideas.json","application/json",use_container_width=True)
        md="\\n\\n".join(f"# {e['title']}\\nEmotion: {e['emotion']}\\nSaved: {e['created']}\\n\\n## Story\\n{e['story']}\\n\\n## Lyrics / notes\\n{e['lyrics']}" for e in st.session_state.entries)
        st.download_button("Download readable journal (Markdown)",md,"soundmind_journal.md","text/markdown",use_container_width=True)

elif page=="Progress":
    st.header("Creative Progress")
    st.write("Progress isn't about writing more. It's about noticing how your ideas develop.")
    a,b,c=st.columns(3)
    a.metric("Saved ideas",len(st.session_state.entries))
    b.metric("Emotions explored",len(set(e["emotion"] for e in st.session_state.entries)))
    c.metric("Feedback sessions",len(st.session_state.feedback))
    if st.session_state.entries:
        st.subheader("Recent activity")
        for e in reversed(st.session_state.entries[-5:]): st.write(f"**{e['created']}** · {e['title']} · {e['emotion']}")
    else: st.info("Your activity will appear here as you save ideas.")
    st.caption("This prototype tracks activity in the current session. Permanent storage can be added later.")

st.divider()
st.caption("SOUNDMIND · Human creativity first. AI as a companion, never a replacement.")
