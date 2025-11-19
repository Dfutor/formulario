import { createRouter, createWebHistory } from "vue-router";
import LoginView from "../views/LoginView.vue";
import RegisterView from "../views/RegisterView.vue";
import PasswordsView from "../views/PasswordsView.vue";

const routes = [
  {
    path: "/",
    redirect: "/login",
  },
  {
    path: "/login",
    name: "Login",
    component: LoginView,
    meta: { guestOnly: true },
  },
  {
    path: "/register",
    name: "Register",
    component: RegisterView,
    meta: { guestOnly: true },
  },
  {
    path: "/passwords",
    name: "Passwords",
    component: PasswordsView,
    meta: { requiresAuth: true },
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

// Guards: proteger /passwords y evitar que logueado vuelva a /login
router.beforeEach((to, from, next) => {
  const isLoggedIn = !!localStorage.getItem("authToken");

  if (to.meta.requiresAuth && !isLoggedIn) {
    next({ name: "Login" });
  } else if (to.meta.guestOnly && isLoggedIn) {
    next({ name: "Passwords" });
  } else {
    next();
  }
});

export default router;
