<template>
  <div class="app">
    <header class="app-header">
      <div class="logo-title">
        <span class="logo-key">🔑</span>
        <h1>Gestor de Contraseñas</h1>
      </div>

      <nav class="app-nav">
        <router-link to="/login" v-if="!isLoggedIn">Login</router-link>
        <router-link to="/register" v-if="!isLoggedIn">Registro</router-link>

        <template v-else>
          <span class="user-chip">
            {{ userEmail }}
          </span>
          <router-link to="/passwords">Mis contraseñas</router-link>
          <button class="btn-secondary" @click="logout">Cerrar sesión</button>
        </template>
      </nav>
    </header>

    <main class="app-main">
      <router-view />
    </main>

    <footer class="app-footer">
      <small>Proyecto académico - Flask + Vue</small>
    </footer>
  </div>
</template>

<script>
export default {
  name: "App",
  computed: {
    isLoggedIn() {
      return !!localStorage.getItem("authToken");
    },
    userEmail() {
      return localStorage.getItem("userEmail") || "Usuario";
    },
  },
  methods: {
    logout() {
      localStorage.removeItem("authToken");
      localStorage.removeItem("userEmail");
      this.$router.push({ name: "Login" });
    },
  },
};
</script>
