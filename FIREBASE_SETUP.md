# Firebase setup

The app uses Firebase Authentication for sign-in and Cloud Firestore for shared
library data. There is no first-visit setup flow or public app sign-up screen.

## 1. Create the Firebase project

1. In the [Firebase Console](https://console.firebase.google.com/), create a
   project and register a Web app.
2. Enable **Authentication → Sign-in method → Email/Password**.
3. Create a **Cloud Firestore** database.
4. Publish this repository's `firestore.rules` from
   **Firestore Database → Rules**.
5. In **Project settings → General → Your apps**, copy the Web app config.
6. In **Authentication → Settings → Authorized domains**, add
   `library-codex-schoolgit-kqfgvwbenzh24h3nmdxgzr.streamlit.app` if it is not
   already listed.

The Firebase Web app config is intended to be visible to browsers. Do not use a
service-account key or private credentials in the app.

## 2. Add the Web app config to Streamlit

Open the app's **Settings → Secrets** in Streamlit Community Cloud and add the
values from the Firebase Web app config:

```toml
[firebase]
apiKey = "your-web-api-key"
authDomain = "your-project.firebaseapp.com"
projectId = "your-project-id"
appId = "your-web-app-id"
```

Save the secrets and restart the app.

## 3. Create accounts and assign roles

Create one developer account and one or more librarian accounts in
**Authentication → Users → Add user**. Do not share the developer password.

For each account, copy its **UID** from Authentication and create a Firestore
document at `users/{UID}` with exactly one field:

```json
{ "role": "developer" }
```

Use `"role": "librarian"` for staff. Accounts without one of these role
documents cannot access the library data. The app does not let users create or
change roles; assign roles only in the Firebase Console.

The Firestore rules allow developers to manage settings, students, and teachers.
Developers and librarians can read shared library data and update loans.
