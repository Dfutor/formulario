<template>
  <form class="form" @submit.prevent="onSubmit">
    <label>
      Plataforma
      <input v-model="localData.plataforma" type="text" required />
    </label>

    <label>
      Usuario de la plataforma
      <input v-model="localData.usuario_plataforma" type="text" required />
    </label>

    <label>
      Contraseña de la plataforma
      <input v-model="localData.password" type="password" required />
    </label>

    <label>
      Notas
      <textarea v-model="localData.notas" rows="3"></textarea>
    </label>

    <button class="btn-primary" type="submit">
      {{ submitText }}
    </button>
  </form>
</template>

<script>
export default {
  name: "PasswordForm",
  props: {
    modelValue: {
      type: Object,
      default: () => ({
        plataforma: "",
        usuario_plataforma: "",
        password: "",
        notas: "",
      }),
    },
    submitText: {
      type: String,
      default: "Guardar",
    },
  },
  emits: ["submit"],
  data() {
    return {
      localData: { ...this.modelValue },
    };
  },
  watch: {
    modelValue: {
      deep: true,
      handler(newVal) {
        this.localData = { ...newVal };
      },
    },
  },
  methods: {
    onSubmit() {
      this.$emit("submit", { ...this.localData });
    },
  },
};
</script>
