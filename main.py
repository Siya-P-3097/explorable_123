import streamlit as st
import random
import time

st.set_page_config(page_title="lefties vs. righties explorable",page_icon="👍")

st.markdown("""
<style>
@import url('https://googleapis.com');
.stApp { background-color: #4a2c5a; color: #f3e6f8; font-family: 'Fredoka', sans-serif; }
</style>
""", unsafe_allow_html=True)

st.title("Lefties vs. Righties")
st.header("explore cross dominance and how basic things are different for left handed or right handed people")
st.divider()

if "stage" not in st.session_state:
    st.session_state.stage = 1

# stage 1
if st.session_state.stage == 1:
    st.write("around 90/100 of people are right handed and 10/100 are left handed. also the left side of your brain controls your right hand and the right side controls your left")
    
    handoption = ["right", "left"]
    hand = st.radio("which hand are you using to experiment: ", handoption)
    
    if st.button("next-->✨"):
        st.session_state.chosen_hand = hand
        st.session_state.stage = 2
        st.rerun()

# stage 2
elif st.session_state.stage == 2:
    st.subheader(f"You picked: {st.session_state.chosen_hand} hand")
    st.write("now let's test cross dominance...")
    st.write("basically handedness isn't just 100 percent left or right. a lot of people use different hands for different stuff (especially lefties since everything is made for right hands)")

    q1 = st.radio("writing:", ["left", "right"], horizontal=True)
    q2 = st.radio("scissors:", ["left", "right"], horizontal=True)
    q3 = st.radio("throwing a ball:", ["left", "right"], horizontal=True)
    q4 = st.radio("using a spoon:", ["left", "right"], horizontal=True)
    q5 = st.radio("opening a jar:", ["left", "right"], horizontal=True)

    answers = [q1, q2, q3, q4, q5]
    right_count = answers.count("right")
    right_pct = int((right_count / 5) * 100)
    left_pct = 100 - right_pct
    st.session_state.right_pct = right_pct
    st.session_state.left_pct = left_pct

    st.divider()
    st.write(f"your split: {left_pct}% left / {right_pct}% right")
    st.progress(right_pct / 100)

    if right_pct == 100:
        st.write("100 percent right handed")
    elif left_pct == 100:
        st.write("100 percent left handed")
    else:
        st.write("you're cross dominant (you use both hands for different things)")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ back"):
            st.session_state.stage = 1
            st.rerun()
    with col2:
        if st.button("next-->✨"):
            st.session_state.stage = 3
            st.rerun()


# stage 3
elif st.session_state.stage == 3:
    st.subheader("everything is built for righties")
    st.write("if you're right handed you never really notice how tools are shaped. for lefties, basic stuff gets annoying fast:")
    st.write("- **spiral notebooks:** the metal rings dig straight into your wrist while you write")
    st.write("- **scissors:** when you hold normal scissors in your left hand, the top blade blocks your view of the line you're cutting")
    st.write("- **phones & controllers:** buttons and menus are usually placed where a right thumb naturally reaches")

    st.divider()
    st.write("try clicking the real button below using your **non-dominant hand** (or your left hand if you're a righty) without hitting the decoy buttons")

    if "clicks" not in st.session_state:
        st.session_state.clicks = 0

   
    spacer, tight_col = st.columns([4, 1])
    with tight_col:
        if st.button("✨", key="decoy1"):
            st.session_state.clicks += 1
        if st.button("🌸", key="decoy2"):
            st.session_state.unlocked_stage4 = True
        if st.button("🍡", key="decoy3"):
            st.session_state.clicks += 1

    if st.session_state.clicks > 0:
        st.write(f"misclicks: {st.session_state.clicks} (annoying right? that's how normal tools feel to lefties)")

    if st.session_state.get("unlocked_stage4", False):
        st.success("good job! now imagine doing that every day with scissors and desk arrangments")

    st.divider()
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ back"):
            st.session_state.stage = 2
            st.rerun()
    with col2:
        if st.button("next-->✨"):
            st.session_state.stage = 4
            st.rerun()


# stage 4
elif st.session_state.stage == 4:
    st.subheader("why haven't lefties disappeared? ")
    st.write("if being left handed is annoying in daily life, why are 10% of people still lefties after thousands of years?")
    st.write("scientists call it the **fighting hypothesis**: in 1v1 sports like boxing, fencing, tennis, and baseball, righties barely ever practice against lefties. meanwhile lefties practice against righties 90% of the time,so lefties get a massive surprise advantage.")

    st.divider()
    lefty = st.slider("change the % of lefties in a sport:", min_value=5, max_value=50, value=10, step=5)

    if st.button("simulate matches ⚔️"):
        
        surprise_bonus = (50 - lefty) * 0.45
        lefty_win_chance = 50 + surprise_bonus
        
        leftywins = 0
        for _ in range(100):
            if random.uniform(0, 100) < lefty_win_chance:
                leftywins += 1
        rightywins = 100 - leftywins

        st.write(f"**results out of 100 matches (with {lefty}% lefties in the league):**")
        st.write(f"lefties won: **{leftywins}** | righties won: **{rightywins}**")
        st.progress(leftywins / 100)

        if lefty <= 15:
            st.success("because lefties are rare, righties aren't ready for their angles, lefties dominate!")
        elif lefty >= 45:
            st.info("now that lefties are common, everyone is used to playing them so it's basically a 50/50 toss-up.")
        else:
            st.write("as lefties get more common, their surprise advantage shrinks.")

    st.divider()
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ back"):
            st.session_state.stage = 3
            st.rerun()
    with col2:
        if st.button("next-->✨"):
            st.session_state.stage = 5
            st.rerun()


# stage 5
elif st.session_state.stage == 5:
    st.subheader("left hand vs. right hand speed test")
    st.write("even if you're cross dominant, one hand usually has better control on a mouse or trackpad. test both hands by clicking the target 8 times as fast as you can.")

    if "r_count" not in st.session_state:
    st.session_state.r_count = 0
if "r_start" not in st.session_state:
    st.session_state.r_start = 0.0
if "r_time" not in st.session_state:
    st.session_state.r_time = None

if "l_count" not in st.session_state:
    st.session_state.l_count = 0
if "l_start" not in st.session_state:
    st.session_state.l_start = 0.0
if "l_time" not in st.session_state:
    st.session_state.l_time = None

if "target_pos" not in st.session_state:
    st.session_state.target_pos = 1

    test_hand = st.radio("which hand are you testing right now:", ["right hand", "left hand"], horizontal=True)
    st.divider()

    cols = st.columns(4)
    with cols[st.session_state.target_pos]:
        if st.button("🎯 click", key="speed_target"):
            now = time.time()
            st.session_state.target_pos = random.randint(0, 3)

            if test_hand == "right hand":
                if st.session_state.r_count == 0:
                    st.session_state.r_start = now
                st.session_state.r_count += 1
                if st.session_state.r_count >= 8:
                    st.session_state.r_time = round(now - st.session_state.r_start, 2)
                    st.session_state.r_count = 0
            else:
                if st.session_state.l_count == 0:
                    st.session_state.l_start = now
                st.session_state.l_count += 1
                if st.session_state.l_count >= 8:
                    st.session_state.l_time = round(now - st.session_state.l_start, 2)
                    st.session_state.l_count = 0
            st.rerun()

    if test_hand == "right hand":
        st.write(f"right hand clicks: {st.session_state.r_count} / 8")
    else:
        st.write(f"left hand clicks: {st.session_state.l_count} / 8")

    st.divider()
    st.write("your times:")
    st.write(f"- right hand: {st.session_state.r_time}s" if st.session_state.r_time else "- right hand: not tested yet")
    st.write(f"- left hand: {st.session_state.l_time}s" if st.session_state.l_time else "- left hand: not tested yet")

    if st.session_state.r_time and st.session_state.l_time:
        diff = round(abs(st.session_state.r_time - st.session_state.l_time), 2)
        faster = "right" if st.session_state.r_time < st.session_state.l_time else "left"
        st.write(f"your {faster} hand was faster by {diff} seconds")

    st.divider()
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ back"):
            st.session_state.stage = 4
            st.rerun()
    with col2:
        if st.button("next-->✨"):
            st.session_state.stage = 6
            st.rerun()

#stage 6
# stage 6
elif st.session_state.stage == 6:
    st.subheader("build your desk setup")
    st.write("pick which version of each item you use every day and see how comfortable your setup actually is")

    # see which hand they mostly use from stage 2
    if st.session_state.get("left_pct", 0) > 50:
        mainhand = "lefty"
    else:
        mainhand = "righty"

    st.write(f"testing setup for a **{mainhand}** user:")

    item1 = st.radio("scissors:", ["righty", "lefty"], horizontal=True)
    item2 = st.radio("computer mouse:", ["righty", "lefty"], horizontal=True)
    item3 = st.radio("spiral notebook:", ["righty", "lefty"], horizontal=True)
    item4 = st.radio("measuring cup / mug:", ["righty", "lefty"], horizontal=True)

    items = [item1, item2, item3, item4]
    matches = items.count(main_hand)
    comfort = matches * 25
    st.session_state.setup_comfort = comfort

    st.divider()
    st.write(f"setup comfort score: {comfort}%")
    st.progress(comfort / 100)

    # react to specific mismatches in your own words!
    if item1 != main_hand:
        st.write("- **scissors:** YOUR REACTION HERE")
    if item2 != main_hand:
        st.write("- **mouse:** YOUR REACTION HERE")
    if item3 != main_hand:
        st.write("- **notebook:** YOUR REACTION HERE")
    if item4 != main_hand:
        st.write("- **mug:** YOUR REACTION HERE")

    if comfort == 100:
        st.success("YOUR 100% COMFORT MESSAGE HERE")
    elif comfort == 0:
        st.error("YOUR 0% COMFORT MESSAGE HERE")

    st.divider()
    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ back"):
            st.session_state.stage = 5
            st.rerun()
    with col2:
        if st.button("finish-->✨"):
            st.session_state.stage = 7
            st.rerun()

    
# stage 7 (ending summary)
elif st.session_state.stage == 7:
    st.subheader("your results summary")
    st.write("here is everything you tested:")

    st.write(f"- **starting hand:** {st.session_state.get('chosen_hand', 'not picked')}")
    st.write(f"- **cross dominance split:** {st.session_state.get('left_pct', 0)}% left / {st.session_state.get('right_pct', 0)}% right")
    st.write(f"- **misclicks on the righty button test:** {st.session_state.get('clicks', 0)}")

    r_time = st.session_state.get("r_time")
    l_time = st.session_state.get("l_time")
    if r_time and l_time:
        st.write(f"- **speed test:** right hand {r_time}s vs. left hand {l_time}s")
    else:
        st.write("- **speed test:** you skipped testing one or both hands")

    st.divider()
    st.write("handedness isn't just picking one hand,it affects how your brain works, how easy everyday objects are to use, and even how people play sports.")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("⬅️ back"):
            st.session_state.stage = 6
            st.rerun()
    with col2:
        if st.button("restart 🔄"):
            for k in list(st.session_state.keys()):
                del st.session_state[k]
            st.rerun()

