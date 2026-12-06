# Optional graphics and motion

Name what the effect helps someone notice, understand, or feel at this moment in the product. A single atmospheric reveal can belong on an exhibition opener. An ambient loop beside an operations form can work against concentration. Test the design with the effect off and keep the calmer version when the improvement is marginal.

## Choose the lightest technique

| Need | Approach |
| --- | --- |
| Small halo, reflection, tactile control, or a one-time reveal | Use a still or a bounded CSS layer. Transition opacity or transform when it communicates change. |
| A plotted trace, procedural grain, or 2D composition that responds to data or input | Try Canvas 2D. Use an existing p5.js setup when sketching or generative drawing is central. Render on demand, using `noLoop()` and `redraw()` for a p5 sketch that only changes on input. Draw decorative grain once, or use an optimized image for a fixed texture. [p5.js `noLoop`](https://p5js.org/reference/p5/noLoop/) |
| Real depth, occlusion, viewpoint changes, or an essential shader | Use the project's graphics stack, or evaluate Three.js or WebGL when the visual genuinely depends on those capabilities. Keep the scene small and render on input, data changes, or resize where possible. [Three.js rendering on demand](https://threejs.org/manual/pages/rendering-on-demand.html) |

Example. An audio editor can draw the current clip's waveform on Canvas 2D and update it when the clip or viewport changes. Put transport buttons, time, and keyboard scrubbing in accessible UI. An exhibition site can give a sculpture a small Three.js object viewer with drag or button controls and a still of the same view. For the glint on an ordinary button, use CSS.

## Protect the interaction

- Render the usable page and a static poster or simplified view first. Load the effect only when its region is relevant, using an existing lazy boundary or an idle path when appropriate. Keep navigation and input ready. Decorative canvases belong behind the content, can be `aria-hidden`, and should leave pointer and scroll interactions to the page.
- Provide the same meaning via text, data, or accessible controls when the graphic is functional. Give an interactive canvas accessible equivalents for its actions, focus, and states. Use the static or simplified version with reduced motion, unsupported graphics, or a lost WebGL context. Keep an essential interactive graphic usable without ornamental motion.
- For continuous motion that earns its cost, pause when offscreen or when the document is hidden. Cap pixel density and total drawing-buffer size based on the canvas dimensions and measured cost. Prefer one scene, a few materials, and a low-cost render path. Expensive bloom, multiple full-size transparent layers, or unbounded particle counts need a demonstrated reason.
- On teardown, cancel pending frames, remove listeners and observers, and release resources the effect owns. In p5.js remove the sketch instance. In Three.js dispose of owned geometries, materials, textures, render targets, and the renderer as applicable. Avoid disposing of shared resources another view still needs. [p5.js `remove`](https://p5js.org/reference/p5/remove/) · [Three.js disposal](https://threejs.org/manual/pages/how-to-dispose-of-objects.html)
- Exercise the feature on a representative low-power device or constrained browser profile. Compare with the static version using the same first load, scroll, and primary action. Look for delayed input, dropped frames, long tasks, and unnecessary work when idle or hidden. Reduce resolution, scene complexity, or update frequency when it stutters. Keep the fallback if the effect still interferes. [MDN WebGL best practices](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices) · [MDN Page Visibility API](https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API)
