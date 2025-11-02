import time
import streamlit as st

from main import simulate_game


st.title('Monty Hall Problem Simulation')
st.image('../assets/app_header.jpg')
'''

'''
repeat = st.number_input('Enter number of games to simulate', min_value= 1, max_value= 100000, value= 100)

col1, col2 = st.columns(2)

with col1:
    st.subheader('Win Percentage Without Switching')
    # An empty chart
    chart1 = st.line_chart()

with col2:
    st.subheader('Win Percentage With Switching')
    # An empty chart
    chart2 = st.line_chart()

win_with_switch = 0
win_without_switch = 0
progress = st.progress(0)

for i in range(1, repeat + 1):
    # Run one round of the Monty Hall simulation
    num_wins_without_switch, num_wins_with_switch = simulate_game(1)

    # Accumulate total wins for both strategies
    win_without_switch += num_wins_without_switch
    win_with_switch += num_wins_with_switch

    # Update charts to show the current win percentages
    chart1.add_rows([(win_without_switch / i) * 100])
    chart2.add_rows([(win_with_switch / i) * 100])

    # Update progress bar based on iteration count
    progress.progress(i / repeat)

    time.sleep(0.02)