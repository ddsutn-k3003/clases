<div align="center">

# 📚 Clases de Diseño de Sistemas de Información

**Curso K3003 · DDSI · UTN FRBA**

[**Ver las clases online →**](https://ddsutn-k3003.github.io/clases/)

</div>

---

Este repositorio reúne **todas las clases del curso** en un solo lugar. Cada clase tiene sus **diapositivas** (se abren en el navegador) y un **apunte** con la teoría completa, en PDF.

## 👩‍🎓 Si sos alumno

Entrá a **https://ddsutn-k3003.github.io/clases/**. Vas a ver el índice con todas las clases, ordenadas por número.

- Cada clase tiene las diapositivas y el apunte en PDF. Algunas tienen además una práctica en PDF.
- Para estudiar podés usar el apunte, los complementos del cronograma, la bibliografía del final y tus notas de clase.
- Navegá con las flechas del teclado (← →) o haciendo clic en los bordes de la pantalla.
- Apretá `o` para ver un resumen con todas las diapositivas, y `f` para pantalla completa.
- Si preferís leer sin conexión, descargá los **PDF**.

No necesitás instalar nada.

## 🧱 Cómo está armado

```
clases/
├── clases/                  una carpeta por clase (C01-presentacion-uml, C02-patrones-tpa, ...)
│   └── C04-capas-arquitecturas/
│       ├── slides.md        diapositivas
│       ├── apunte.md        apunte (se construye a apunte.pdf)
│       ├── practica.md      práctica opcional (se construye a practica.pdf)
│       ├── figuras.py       figuras del apunte y la práctica
│       └── practica/        escenarios .arch para el simulador Nodarium
├── shared/                  componentes, estilos y configuración comunes
│   ├── components/
│   ├── layouts/
│   ├── sims/lb/             simulaciones de load balancing (adaptadas de Gastón Prieto)
│   └── styles/
├── scripts/                 comandos de desarrollo, construcción y creación de clases
└── .github/workflows/       publicación automática
```

**Tecnologías**

- [Slidev](https://sli.dev): presentaciones en Markdown
- [Vue](https://vuejs.org): componentes interactivos y animados
- [Mermaid](https://mermaid.js.org): diagramas dentro de las diapositivas
- [Node.js](https://nodejs.org) y [npm](https://www.npmjs.com): herramientas de construcción
- [GitHub Actions](https://docs.github.com/actions) y [GitHub Pages](https://pages.github.com): construcción y publicación automáticas

## 🙏 Créditos

- Las simulaciones de load balancing de la clase 4 están adaptadas de la presentación interactiva de **Gastón Prieto** ([gastonprieto/presentacion-load-balancer](https://github.com/gastonprieto/presentacion-load-balancer)), con su autorización.
- Los desafíos de práctica usan [Nodarium](https://nodarium.shichi.app), el simulador de arquitecturas de Gastón Prieto.
