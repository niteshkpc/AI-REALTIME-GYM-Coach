
import streamlit as st

from services.auth.login_wall import render_login_wall
from services.state.session_default import initial_session_defaults
from services.config.workout_config import EXERCISE_OPTIONS


def main():
    st.set_page_config(
        page_icon="🏋️‍♂️",
        page_title="AI Real-Time Gym Coach",
        initial_sidebar_state="expanded",
        layout="centered"
    )

    # Initialize session defaults
    initial_session_defaults()

    # Safety initialization
    if "username" not in st.session_state:
        st.session_state["username"] = None

    if "workout_started" not in st.session_state:
        st.session_state["workout_started"] = False

    # Login wall
    if not render_login_wall():
        return

    workout_started = st.session_state.get("workout_started", False)

    with st.sidebar:
        st.title("🏋️‍♂️ AI Real-Time Gym Coach")

        username = st.session_state.get("username")

        if username:
            st.caption(f"👤 Logged in as: {username}")

        st.divider()

        st.subheader("Workout Plan")

        if not workout_started:
            st.selectbox(
                "Exercise",
                options=EXERCISE_OPTIONS,
                key="plan_exercises"
            )

            st.number_input(
                "Sets",
                min_value = 1,
                max_value = 50,
                key = "plan_sets",
                step = 1
            )

            st.number_input(
                "Reps",
                min_value = 1,
                max_value = 50,
                key = "plan_reps",
                step = 1 
            )

            st.markdown("")

            start_session_button = st.button(
                "Start Session",
                width="stretch",
                key="start_session_button"
            )

            if start_session_button:
                st.session_state["workout_started"] = True

                st.rerun()
        else:
            exercise = st.session_state.get("plan_exercises")
            sets = st.session_state.get("plan_sets")
            reps = st.session_state.get("plan_reps")

            st.info(
                f"**{exercise}** -- {sets} Sets / {reps} Reps"
            )

            End_session_button =st.button(
                "End Session",
                width="stretch",
                key="end_session_button",
            )

            if End_session_button:
                st.session_state["workout_started"] = False

                st.rerun()

        if workout_started:
            st.divider()

            exercise = st.session_state.get("plan_exercises")
            total_reps = st.session_state.get("reps")
            current_set_reps = st.session_state.get("current_set_reps")
            reps_per_set = st.session_state.get("plan_reps")
            sets_completed = st.session_state.get("sets_completed")
            target_sets = st.session_state.get("plan_sets")

            st.subheader("Workout Progress")

            st.metric(
                label = "Total Reps",
                value = f"{total_reps}"
            )

            st.metric(
                label = "Current Set Reps",
                value = f"{current_set_reps}/{reps_per_set}"
            )
            
            st.metric(
                label = "Sets Completed",
                value = f"{sets_completed}/{target_sets}"
            )

            st.divider()

            if exercise == "Squats":
                st.subheader("Squats Instructions")
                st.metric("Knee Angle", f"{st.session_state.get('knee_angle')}°")
                st.metric("Back Angle", f"{st.session_state.get('back_angle')}°")
                st.metric("Depth Angle", f"{st.session_state.get('depth_angle')}°")
                st.markdown("**Exercise Instructions:**")
                st.markdown(
                    "- Stand with your feet shoulder-width apart.\n"
                    "- Lower your body by bending your knees and hips.\n"
                    "- Keep your back straight and chest up.\n"
                    "- Go down until your thighs are parallel to the ground.\n"
                    "- Push through your heels to return to the starting position."
                )

            elif exercise == "Push-ups":
                st.subheader("Push-ups Instructions")
                st.metric("Elbow Angle", f"{st.session_state.get('elbow_angle')}°")
                st.metric("Body Alignment", f"{st.session_state.get('body_alignment')}°")
                st.metric("Hip Position", f"{st.session_state.get('hip_status')}°")
                st.markdown("**Exercise Instructions:**")
                st.markdown(
                    "- Start in a plank position with your hands shoulder-width apart.\n"
                    "- Lower your body until your chest nearly touches the floor.\n"
                    "- Keep your elbows at a 45-degree angle from your body.\n"
                    "- Push back up to the starting position."
                )

            elif exercise == "Biceps Curls (Dumbbells)":
                st.subheader("Biceps Curls (Dumbbells) Instructions")
                st.metric("Elbow Angle", f"{st.session_state.get('elbow_angle')}°")
                st.metric("Shoulder Position", f"{st.session_state.get('shoulder_status')}°")
                st.metric("Bicep Angle", f"{st.session_state.get('bicep_angle')}°")
                st.markdown("**Exercise Instructions:**")
                st.markdown(
                    "- Stand with your feet shoulder-width apart, holding a dumbbell in each hand.\n"
                    "- Keep your elbows close to your torso and rotate the palms of your hands until they are facing forward.\n"
                    "- Curl the weights while contracting your biceps.\n"
                    "- Continue to raise the weights until your biceps are fully contracted and the dumbbells are at shoulder level.\n"
                    "- Slowly lower the dumbbells back to the starting position."
                )

            elif exercise == "Shoulder Press":
                st.subheader("Shoulder Press Instructions")
                st.metric("Elbow Angle", f"{st.session_state.get('elbow_angle')}°")
                st.metric("Shoulder Position", f"{st.session_state.get('shoulder_status')}°")
                st.metric("Arm Extension", f"{st.session_state.get('arm_status')}°")
                st.metric("Back Arch", f"{st.session_state.get('back_arch_status')}°")
                st.markdown("**Exercise Instructions:**")
                st.markdown(
                    "- Stand with your feet shoulder-width apart, holding a dumbbell in each hand at shoulder height.\n"
                    "- Keep your elbows bent and palms facing forward.\n"
                    "- Press the dumbbells upward until your arms are fully extended overhead.\n"
                    "- Slowly lower the dumbbells back to shoulder height."
                ) 

            elif exercise == "Lunges":
                st.subheader("Lunges Instructions")
                st.metric("Front Knee Angle", f"{st.session_state.get('front_knee_angle')}°")
                st.metric("Torso Angle", f"{st.session_state.get('torso_angle')}°")
                st.metric("Balance Status", f"{st.session_state.get('balance_status')}")
                st.markdown("**Exercise Instructions:**")
                st.markdown(
                    "- Stand upright with your feet together.\n"
                    "- Step forward with one leg, lowering your hips until both knees are bent at about a 90-degree angle.\n"
                    "- Ensure your front knee is directly above your ankle and not pushed out too far.\n"
                    "- Keep your torso upright and engage your core.\n"
                    "- Push back to the starting position and repeat with the other leg."
                )
            
            

if __name__ == "__main__":
    main()
