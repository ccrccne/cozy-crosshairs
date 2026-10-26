<p align="center"><img src="publicar/avatar.png" width="96" alt="Icono de Cozy Crosshairs"></p>

# Cozy Crosshairs

Un paquete de texturas para Minecraft con 15 miras pequeñas para el centro de la pantalla: estrella, luna, mariposa, copo de nieve y más. Funciona sin mods.

![Las 15 miras](images/catalogo.png)

![En el juego](publicar/galeria/2-en-el-juego.jpg)

## Qué hace
- **15 formas**: punto, mini cruz, anillo, anillo con punto, estrella, destello, luna, flor, huella, nube, rombo, copo de nieve, esquinas, flecha y mariposa.
- **Pequeñas**: del tamaño de la mira original o menos, para que no tapen lo que miras.
- **Siempre visibles**: cambian de color según lo que haya detrás, igual que la mira original.
- Cada forma es un paquete aparte; elige la que más te guste.

## Instalación
1. Descarga el zip de la forma que quieras desde [Releases](https://github.com/ccrccne/cozy-crosshairs/releases). El nombre termina en `+26.3`, `+1.21.1` o `+1.20.1`.
2. En Minecraft ve a **Opciones → Paquetes de recursos → Abrir carpeta de paquetes** y pon el zip ahí, sin descomprimir.
3. Pásalo a la columna de la derecha y pulsa **Listo**.

Funciona en **Minecraft 26.3**, **1.21 / 1.21.1** y **1.20 / 1.20.1** (Java), con Forge, NeoForge, Fabric u OptiFine, y en cualquier servidor.

## Cómo se hace
- [`build.py`](build.py): cada mira está dibujada píxel por píxel en el propio script; genera un zip por forma y versión.
- [`preview.py`](preview.py): genera el catálogo.

```bash
python build.py
python preview.py
```

## Licencia
Los scripts y las miras son [MIT](LICENSE). En 1.20.1 el paquete incluye la hoja `icons.png` original de Minecraft (propiedad de Mojang) con la mira cambiada. No es un producto oficial de Minecraft; no está aprobado ni asociado con Mojang o Microsoft.

Hecho por **ccrccne** · [ccrccne.github.io](https://ccrccne.github.io) · [Ko-fi](https://ko-fi.com/ccrccne)
