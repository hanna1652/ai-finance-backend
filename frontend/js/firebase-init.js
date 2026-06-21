import { initializeApp } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-app.js";
import { getAuth } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-auth.js";
import { getFirestore } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-firestore.js";

const firebaseConfig = {
  apiKey: "AIzaSyCYVpoX02VyNIp6vvMiWlwVGewHyLent9E",
  authDomain: "ai-learning-finance.firebaseapp.com",
  projectId: "ai-learning-finance",
  storageBucket: "ai-learning-finance.firebasestorage.app",
  messagingSenderId: "1017185424490",
  appId: "1:1017185424490:web:937b36f26108d30c25e613",
  measurementId: "G-80BLKLXJ17"
};

const app = initializeApp(firebaseConfig);
export const auth = getAuth(app);
export const db = getFirestore(app);