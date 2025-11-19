<template>
  <div class="view-card">
    <h2 class="view-title">Registro</h2>

    <form class="form" @submit.prevent="onSubmit">
      <label>
        Nombre
        <input v-model.trim="nombre" type="text" required />
      </label>

      <label>
        Email
        <input v-model.trim="email" type="email" required />
      </label>

      <label>
        Contraseña
        <input v-model="password" type="password" required minlength="4" />
      </label>

      <label>
        Confirmar contraseña
        <input
          v-model="passwordConfirm"
          type="password"
          required
          minlength="4"
        />
      </label>

      <button class="btn-primary" type="submit" :disabled="loading">
        {{ loading ? "Creando cuenta..." : "Registrarse" }}
      </button>

      <p style="font-size: 0.8rem; text-align: center; margin-top: 0.5rem">
        ¿Ya tienes cuenta?
        <router-link to="/login">Inicia sesión</router-link>
      </p>

      <div v-if="error" class="alert error">
        {{ error }}
      </div>
      <div v-if="success" class="alert success">
        {{ success }}
      </div>
    </form>
  </div>
</template>

<script>
import api from "../services/api";

export default {
  name: "RegisterView",
  data() {
    return {
      nombre: "",
      email: "",
      password: "",
      passwordConfirm: "",
      loading: false,
      error: "",
      success: "",
    };
  },
  methods: {
    async onSubmit() {
      this.error = "";
      this.success = "";

      if (this.password !== this.passwordConfirm) {
        this.error = "Las contraseñas no coinciden.";
        return;
      }

      this.loading = true;
      try {
        await api.register({
          nombre: this.nombre,
          email: this.email,
          password: this.password,
        });

        this.success = "Registro exitoso. Ahora puedes iniciar sesión.";
        this.nombre = "";
        this.email = "";
        this.password = "";
        this.passwordConfirm = "";
      } catch (err) {
        this.error =
          err.response?.data?.message ||
          "Error al registrarte. Inténtalo de nuevo.";
      } finally {
        this.loading = false;
      }
    },
  },
};
</script>
