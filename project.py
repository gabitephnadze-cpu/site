import streamlit as st
import json
import hashlib
import os

USER_DB = 'users.json'


def load_users():
    if os.path.exists(USER_DB):
        with open(USER_DB, 'r') as f:
            return json.load(f)
    return {}


def save_users(users):
    with open(USER_DB, 'w') as f:
        json.dump(users, f)


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def main():
    st.title('Simple Login App')

    menu = ['Home', 'Login', 'Sign up', 'Log out']
    choice = st.sidebar.selectbox('Menu', menu)

    users = load_users()

    if 'logged_in' not in st.session_state:
        st.session_state.logged_in = False
    if 'username' not in st.session_state:
        st.session_state.username = ''

    if choice == 'Home':
        if st.session_state.logged_in:
            st.success(f'You are logged in as {st.session_state.username}')
        else:
            st.info('You are not logged in')
        st.write('Welcome to the Simple Login App')

    elif choice == 'Login':
        if st.session_state.logged_in:
            st.success(f'You are already logged in as {st.session_state.username}')
            st.write('You can see this because you are logged in')
        else:
            st.subheader('Login')
            username = st.text_input('Username', key='login_user')
            password = st.text_input('Password', key='login_pass', type='password')

            if st.button('Login'):
                hashed_pw = hash_password(password)

                if username in users and users[username] == hashed_pw:
                    st.session_state.logged_in = True
                    st.session_state.username = username
                    st.rerun()
                else:
                    st.warning('Incorrect username or password')

    elif choice == 'Sign up':
        st.subheader('Sign up')
        new_user = st.text_input('Username', key='signup_user')
        new_password = st.text_input('Password', type='password', key='signup_pass')

        if st.button('Sign up'):
            if new_user in users:
                st.warning('Username already exists')
            elif new_user == '' or new_password == '':
                st.warning('Username and password cannot be empty')
            else:
                users[new_user] = hash_password(new_password)
                save_users(users)
                st.success('Account created! Go to Login to sign in.')

    elif choice == 'Log out':
        if st.session_state.logged_in:
            st.session_state.logged_in = False
            st.session_state.username = ''
            st.success('You have been logged out')
        else:
            st.info('You are not logged in')


if __name__ == '__main__':
    main()
