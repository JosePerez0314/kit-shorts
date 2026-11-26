# 👋 Empieza aquí (Windows)

No necesitas saber programar. Son 5 pasos y después todo se hace hablando con Claude.

## Lo que necesitas
- Windows 10 u 11, con unos **15 GB libres** (el editor y los modelos de voz a texto ocupan bastante).
- Una cuenta de **Claude** (plan Pro o Max) y la **app de Claude** para escritorio: <https://claude.ai/download>.
- Una cuenta de **ElevenLabs** si vas a usar voces generadas: <https://elevenlabs.io>.

## Paso 1 · Descargar el kit
1. Entra en <https://github.com/JosePerez0314/kit-shorts>.
2. Pulsa el botón verde **Code** → **Download ZIP**.
3. Abre el ZIP y arrastra la carpeta de dentro a **Documentos**. Cámbiale el nombre a `kit-shorts` (que quede `Documentos\kit-shorts`).

## Paso 2 · Instalar
1. Abre la carpeta `kit-shorts` → carpeta `instalar`.
2. Haz **doble clic en `instalar.bat`**.
   - Si Windows dice «Windows protegió su PC», pulsa **Más información** → **Ejecutar de todas formas**.
   - Si pide permiso de administrador, pulsa **Sí**. Puede pedirlo varias veces (una por programa).
3. Espera. La primera vez tarda **20–40 minutos** (descarga el editor y unos 3 GB de modelos). Cuando veas **«¡Listo!»**, pulsa Enter.

El instalador también pone **VS Code**, el programa con el que vas a pegar tu clave en el paso 3.

Si algo sale en rojo o amarillo, no pasa nada: haz una captura y sigue con el paso 3. Claude lo revisa y te dice cómo arreglarlo.

## Paso 3 · Pegar tu clave de ElevenLabs
1. En <https://elevenlabs.io>: tu perfil (abajo a la izquierda) → **API Keys** → **Create API key**. Si vas a usar efectos de sonido, activa el permiso **Sound Effects**. Copia la clave.
2. Abre **VS Code** → **File** → **Open Folder** → elige `Documentos\kit-shorts`.
3. En la lista de la izquierda, abre el archivo **`.env`**. Verás esta línea:
   ```
   ELEVENLABS_API_KEY=pega_aqui_tu_clave
   ```
4. Selecciona `pega_aqui_tu_clave` y pega tu clave encima (**Ctrl+V**), sin espacios ni comillas:
   ```
   ELEVENLABS_API_KEY=sk_1234abcd…   ← tu clave real
   ```
5. Mira la barra de abajo a la derecha de VS Code: si pone **CRLF**, haz clic y elige **LF**.
6. Guarda con **Ctrl+S** y cierra VS Code.

> Si no ves `.env`, copia `.env.example`, pégalo en la misma carpeta y cámbiale el nombre a `.env`.
> **Tu clave nunca se sube a GitHub** (`.env` está excluido) y **no la escribas nunca en el chat de Claude**: Claude la usa sin verla.

## Paso 4 · Abrir el proyecto en Claude
1. Abre la app de Claude e inicia sesión.
2. Arriba, cambia a la pestaña **Code**.
3. Elige la carpeta **`Documentos\kit-shorts`**.
4. Escribe: **`empecemos`**

## Paso 5 · Hablar con el director
El director te da la bienvenida y:
1. comprueba que todo está instalado (si falta algo, te dice exactamente qué hacer);
2. te hace unas preguntas sobre tu canal: de qué trata, para quién es, cómo quieres que se vea y suene;
3. te pide **5–10 enlaces de reels que te gusten** y los analiza con el equipo;
4. crea **tu estilo** (animación, subtítulos, ritmo, sonido) y te enseña una prueba de 10 segundos;
5. comprueba que tu clave de ElevenLabs funciona (sin mostrarla) y apunta tu saldo.

Después, cada video empieza con: *«Quiero hacer un short sobre …»*.

## Cosas que conviene saber
- **Tú decides en 5 momentos:** la idea, el guion, la voz, la prueba de 10 s y el video final. Lo demás lo hacen los agentes.
- **La voz la generas tú** en ElevenLabs con el texto que te da Claude, y pegas el `.mp3` en la carpeta que te indique.
- **Solo te pedirá permiso** para borrar archivos, subir cosas a internet o gastar créditos.
- **Para dejarlo trabajando de noche**, dile «me voy a dormir». Deja el ordenador enchufado y sin suspender (Configuración → Sistema → Inicio/apagado y batería → «Nunca»).
- **Publicar lo haces tú.** El equipo te deja los títulos, descripciones, hashtags y el comentario fijado de cada red, listos para pegar.
- **Para retomar otro día**, abre la carpeta en la pestaña Code y escribe «sigue». Claude lee `RESUME.md` y continúa donde lo dejó.
- **Actualizar el kit:** dile a Claude «actualiza el kit» (hace `git pull`; tus archivos personales no se tocan).

## Problemas típicos
| Qué pasa | Qué hacer |
|---|---|
| `instalar.bat` se cierra enseguida | Clic derecho en `instalar.ps1` → **Ejecutar con PowerShell** |
| «winget no se reconoce» | Microsoft Store → busca «Instalador de aplicación» → Actualizar, y repite el paso 2 |
| La pestaña Code no aparece | Actualiza la app de Claude (menú → Buscar actualizaciones) |
| Claude dice que la clave no funciona (`invalid_api_key`, 400 o 401) | Pídele «comprueba mi clave de ElevenLabs»: ejecuta `comprobar_elevenlabs.py`, dice qué pasa (CRLF, `.env.txt`, comillas…) y lo arregla con `--arreglar`. Si dice que la clave no es válida, crea otra en ElevenLabs y pégala de nuevo |
| Claude dice «permiso denegado» | Díselo tal cual: «¿qué regla falta en settings.json?» |
| Se acabó el uso de Claude a mitad de un video | Espera al reinicio y escribe «sigue»: retoma desde lo que ya está guardado |
