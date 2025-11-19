<template>
  <div class="table-card">
    <div class="table-header">
      <div>
        <h2 style="margin: 0 0 0.25rem 0">Mis contraseñas</h2>
        <small style="color: var(--muted)">
          Gestiona de forma segura las credenciales de tus plataformas.
        </small>
      </div>

      <div style="display: flex; gap: 0.5rem; align-items: center">
        <input
          type="text"
          placeholder="Buscar por plataforma o usuario..."
          v-model="search"
        />
        <button class="btn-primary" @click="openCreate">
          + Nueva contraseña
        </button>
      </div>
    </div>

    <div v-if="error" class="alert error">
      {{ error }}
    </div>

    <table v-if="filteredPasswords.length" class="passwords-table">
      <thead>
        <tr>
          <th>Plataforma</th>
          <th>Usuario</th>
          <th>Contraseña</th>
          <th>Notas</th>
          <th style="width: 150px">Acciones</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="pwd in filteredPasswords" :key="pwd.id">
          <td>{{ pwd.plataforma }}</td>
          <td>{{ pwd.usuario_plataforma }}</td>
          <td>
            <span v-if="!pwd.showPassword">••••••••••</span>
            <span v-else>{{ pwd.password_visible || "********" }}</span>
            <button
              class="btn-secondary"
              style="margin-left: 0.35rem; padding-inline: 0.6rem"
              @click="togglePassword(pwd)"
            >
              {{ pwd.showPassword ? "Ocultar" : "Ver" }}
            </button>
          </td>
          <td>{{ pwd.notas }}</td>
          <td>
            <button
              class="btn-secondary"
              style="margin-right: 0.25rem"
              @click="openEdit(pwd)"
            >
              Editar
            </button>
            <button class="btn-danger" @click="deletePassword(pwd.id)">
              Eliminar
            </button>
          </td>
        </tr>
      </tbody>
    </table>

    <p v-else style="color: var(--muted); font-size: 0.9rem">
      No tienes contraseñas guardadas aún.
    </p>

    <!-- Modal -->
    <div v-if="showForm" class="modal-backdrop">
      <div class="modal">
        <h3 style="margin-top: 0; margin-bottom: 1rem; text-align: center">
          {{ editingPassword ? "Editar contraseña" : "Nueva contraseña" }}
        </h3>
        <PasswordForm
          :modelValue="formData"
          :submitText="editingPassword ? 'Actualizar' : 'Crear'"
          @submit="handleFormSubmit"
        />
        <div style="margin-top: 0.75rem; text-align: center">
          <button class="btn-secondary" @click="closeForm">Cancelar</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import api from "../services/api";
import PasswordForm from "../components/PasswordForm.vue";

export default {
  name: "PasswordsView",
  components: { PasswordForm },
  data() {
    return {
      passwords: [],
      error: "",
      showForm: false,
      editingPassword: null,
      formData: {
        plataforma: "",
        usuario_plataforma: "",
        password: "",
        notas: "",
      },
      search: "",
    };
  },
  computed: {
    filteredPasswords() {
      const term = this.search.toLowerCase().trim();
      if (!term) return this.passwords;
      return this.passwords.filter(
        (p) =>
          p.plataforma.toLowerCase().includes(term) ||
          p.usuario_plataforma.toLowerCase().includes(term)
      );
    },
  },
  created() {
    this.fetchPasswords();
  },
  methods: {
    async fetchPasswords() {
      this.error = "";
      try {
        const response = await api.getPasswords();
        this.passwords = response.data.map((pwd) => ({
          ...pwd,
          showPassword: false,
          password_visible: pwd.password || null,
        }));
      } catch (err) {
        this.error =
          err.response?.data?.message ||
          "No se pudieron cargar las contraseñas.";
      }
    },
    openCreate() {
      this.editingPassword = null;
      this.formData = {
        plataforma: "",
        usuario_plataforma: "",
        password: "",
        notas: "",
      };
      this.showForm = true;
    },
    openEdit(pwd) {
      this.editingPassword = pwd;
      this.formData = {
        plataforma: pwd.plataforma,
        usuario_plataforma: pwd.usuario_plataforma,
        password: "",
        notas: pwd.notas || "",
      };
      this.showForm = true;
    },
    closeForm() {
      this.showForm = false;
      this.editingPassword = null;
    },
    async handleFormSubmit(data) {
      try {
        if (this.editingPassword) {
          await api.updatePassword(this.editingPassword.id, data);
        } else {
          await api.createPassword(data);
        }
        this.closeForm();
        await this.fetchPasswords();
      } catch (err) {
        this.error =
          err.response?.data?.message ||
          "Error al guardar la contraseña.";
      }
    },
    async deletePassword(id) {
      if (!confirm("¿Seguro que deseas eliminar esta contraseña?")) return;
      try {
        await api.deletePassword(id);
        await this.fetchPasswords();
      } catch (err) {
        this.error =
          err.response?.data?.message ||
          "Error al eliminar la contraseña.";
      }
    },
    togglePassword(pwd) {
      pwd.showPassword = !pwd.showPassword;
    },
  },
};
</script>
