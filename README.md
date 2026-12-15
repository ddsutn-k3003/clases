<div align="center">

# 📚 Clases de Diseño de Sistemas de Información

**Curso K3003 · DDSI · UTN FRBA**

[**Ver las clases online →**](https://ddsutn-k3003.github.io/clases/)

</div>

---

Este repositorio reúne **todas las presentaciones del curso** en un solo lugar. Hay una presentación por tema del cronograma, y cada una tiene sus **diapositivas** (se abren en el navegador) y un **apunte** con la teoría completa, en PDF. Una clase puede tener varias presentaciones.

## 👩‍🎓 Si sos alumno

Entrá a **https://ddsutn-k3003.github.io/clases/**. Vas a ver las presentaciones agrupadas por clase, en el orden del cronograma.

- Cada presentación tiene las diapositivas y el apunte en PDF. Algunas tienen además una práctica en PDF.
- Para estudiar podés usar el apunte, los complementos del cronograma, la bibliografía del final y tus notas de clase.
- Navegá con las flechas del teclado (← →) o haciendo clic en los bordes de la pantalla.
- Apretá `o` para ver un resumen con todas las diapositivas, y `f` para pantalla completa.
- Si preferís leer sin conexión, descargá los **PDF**.

No necesitás instalar nada.

## 🧱 Cómo está armado

```
clases/
├── cronograma.json          en qué clase va cada tema, y en qué orden (títulos y códigos del cronograma)
├── temas/                   una carpeta por tema, sin número de clase
│   └── arquitecturas-de-software/
│       ├── slides.md        diapositivas
│       ├── apunte.md        apunte (se construye a apunte.pdf)
│       ├── practica.md      práctica opcional (se construye a practica.pdf)
│       ├── figuras.py       figuras del apunte y la práctica
│       └── practica/        escenarios .arch para el simulador Nodarium
├── shared/                  componentes, estilos y configuración comunes (addon de Slidev)
│   ├── components/
│   ├── layouts/
│   ├── sims/lb/             simulaciones de load balancing (adaptadas de Gastón Prieto)
│   └── styles/
├── scripts/                 comandos de desarrollo, construcción y creación de temas
└── .github/workflows/       publicación automática
```

## ✍️ Si sos docente

- `npm run dev -- unified-modeling-language` abre un tema en modo desarrollo (también sirve el código del cronograma: `npm run dev -- T2`).
- `npm run new -- observabilidad "Observabilidad"` crea la carpeta de un tema nuevo. Después hay que sumarlo a `cronograma.json`, en su clase.
- `npm run apunte -- observabilidad` genera `apunte.pdf` (y `-- <tema> --doc practica` la práctica).
- Para mover un tema de clase, se cambia solo `cronograma.json`: las presentaciones no dicen en qué clase se dan.
- `npm run build` construye todo en `dist/`, con la portada y `classes.json`, el manifiesto que lee la página del curso (una entrada por presentación, en el orden de las clases).

**Tecnologías**

- [Slidev](https://sli.dev): presentaciones en Markdown
- [Vue](https://vuejs.org): componentes interactivos y animados
- [Mermaid](https://mermaid.js.org): diagramas dentro de las diapositivas
- [Node.js](https://nodejs.org) y [npm](https://www.npmjs.com): herramientas de construcción
- [GitHub Actions](https://docs.github.com/actions) y [GitHub Pages](https://pages.github.com): construcción y publicación automáticas

## 🙏 Créditos

- Las simulaciones de load balancing de Arquitecturas de software están adaptadas de la presentación interactiva de **Gastón Prieto** ([gastonprieto/presentacion-load-balancer](https://github.com/gastonprieto/presentacion-load-balancer)), con su autorización.
- Los desafíos de práctica usan [Nodarium](https://nodarium.shichi.app), el simulador de arquitecturas de Gastón Prieto.
