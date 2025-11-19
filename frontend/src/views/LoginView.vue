<template>
  <div class="view-card">
    <h2 class="view-title">Iniciar sesión</h2>

    <form class="form" @submit.prevent="onSubmit">
      <label>
        Email
        <input v-model.trim="email" type="email" required />
      </label>

      <label>
        Contraseña
        <input v-model="password" type="password" required />
      </label>

      <button class="btn-primary" type="submit" :disabled="loading">
        {{ loading ? "Entrando..." : "Entrar" }}
      </button>

      <p style="font-size: 0.8rem; text-align: center; margin-top: 0.5rem">
        ¿No tienes cuenta?
        <router-link to="/register">Regístrate aquí</router-link>
      </p>

      <div v-if="error" class="alert error">
        {{ error }}
      </div>
    </form>
  </div>
</template>

<script>
import api from "../services/api";

export default {
  name: "LoginView",
  data() {
    return {
      email: "",
      password: "",
      loading: false,
      error: "",
    };
  },
  methods: {
    async onSubmit() {
      this.error = "";
      this.loading = true;
      try {
        const response = await api.login({
          email: this.email,
          password: this.password,
        });

        const { token, user } = response.data;

        // IMPORTANTE: guardar token tal cual, sin JSON.stringify
        localStorage.setItem("authToken", token);
        localStorage.setItem("userEmail", user.email);

        this.$router.push({ name: "Passwords" });
      } catch (err) {
        this.error =
          err.response?.data?.message ||
          "Error al iniciar sesión. Verifica tus datos.";
      } finally {
        this.loading = false;
      }
    },
  },
};
</script>
