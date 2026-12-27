# 11. Streamlit app
import asyncio, os
import pandas as pd
import streamlit as st

st.set_page_config(page_title='Kababjees AI', page_icon='🍢')
for key in ['GOOGLE_API_KEY', 'ADMIN_PIN']:
    try: os.environ[key] = st.secrets[key]
    except Exception: pass
from app import logic
from app.agent import chat, Session

st.title('Kababjees Do Darya')
st.caption('Independent app. Orders and bookings are not sent to Kababjees. Use made-up details.')
s = st.session_state
s.setdefault('session', Session()); s.setdefault('history', []); s.setdefault('shown', [])
page = st.sidebar.radio('Go to', ['Chat', 'Menu', 'Staff'])

if page == 'Chat':
    for role, msg in s.shown: st.chat_message(role).write(msg)
    if text := st.chat_input('Order, book a table or ask a question'):
        st.chat_message('user').write(text)
        try:
            with st.spinner('Thinking...'):
                reply, s.history = asyncio.run(chat(text, s.session, s.history))
        except Exception as e:
            reply = f'The assistant is unavailable right now ({type(e).__name__}). Please try again.'
        st.chat_message('assistant').write(reply)
        s.shown += [('user', text), ('assistant', reply)]
elif page == 'Menu':
    query = st.text_input('Search dish or category')
    st.dataframe(pd.DataFrame(logic.search_menu(query) if query else logic.menu().values()), hide_index=True)
    st.write('Prices in Rs, before 15% SST.')
else:
    pin = os.environ.get('ADMIN_PIN')
    if pin and st.text_input('Staff PIN', type='password') == pin:
        for table in logic.FIELDS:
            st.subheader(table.title()); st.dataframe(pd.DataFrame(logic.read(table)))
