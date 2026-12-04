(() => {
  const links = [...document.querySelectorAll('[data-project-shader]')];
  if (!links.length || document.documentElement.classList.contains('project-backdrop')) return;

  const sourceUrl = new URL('./neuform-isolated/sources/ignition-terminal.html', document.currentScript.src);
  let sourcePromise;
  const focusedDocument = (source, project) => {
    const focusStyle = `<style data-threeui-focus>
html,body{width:100%!important;height:100%!important;min-height:0!important;margin:0!important;padding:0!important;overflow:hidden!important;background:#121316!important;color-scheme:dark!important}
body{position:relative!important;display:flex!important;align-items:center!important;justify-content:center!important}
body>*{visibility:hidden!important}
body[data-threeui-ready]>[data-threeui-role]{visibility:visible!important}
[data-threeui-residual],[data-threeui-hidden]{display:none!important}
[data-threeui-role="background"]{position:fixed!important;inset:0!important;width:100%!important;height:100%!important;max-width:none!important;max-height:none!important;z-index:0!important;opacity:1!important;pointer-events:none!important;filter:invert(1) hue-rotate(180deg) saturate(.92) brightness(1.02)!important}
[data-threeui-role="button"]{position:relative!important;z-index:2!important;opacity:1!important;flex:none!important}
[data-threeui-role="button"]:not([data-threeui-preserve-transform]){transform:none!important}
</style>`;
    const focusScript = `<script data-threeui-focus>
(function(){
  var isolated=false;
  function isolate(){
    if(isolated)return;
    var specs=[{selector:'#bg-gl',role:'background'},{selector:'#btn',role:'button'}],roots=[];
    specs.forEach(function(spec){var element=document.querySelector(spec.selector);if(!element)return;element.setAttribute('data-threeui-role',spec.role);if(!roots.some(function(root){return root.contains(element)}))roots.push(element)});
    if(!roots.length)return;
    isolated=true;
    roots.forEach(function(root){document.body.appendChild(root)});
    Array.from(document.body.children).forEach(function(element){if(roots.indexOf(element)!==-1)return;element.setAttribute('data-threeui-residual','');element.setAttribute('aria-hidden','true');if('inert'in element)element.inert=true});
    document.body.setAttribute('data-threeui-ready','');
    var button=document.querySelector('#btn');
    if(button)button.addEventListener('click',function(){parent.postMessage({type:'portfolio-ignition',project:${JSON.stringify(project)}},'*')});
    requestAnimationFrame(function(){window.dispatchEvent(new Event('resize'))});
  }
  function scheduleIsolation(){setTimeout(isolate,100)}
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',scheduleIsolation,{once:true});else scheduleIsolation();
  window.addEventListener('load',isolate,{once:true});
})();
</script>`;
    return source.replace(/<\/head>/i, `${focusStyle}</head>`).replace(/<\/body>/i, `${focusScript}</body>`);
  };

  const mount = (link, source) => {
    if (link.querySelector('iframe')) return;
    const project = link.dataset.projectShader;
    const frame = document.createElement('iframe');
    frame.className = 'shader-project-frame';
    frame.title = `Ignition button for ${project}`;
    frame.setAttribute('aria-hidden', 'true');
    frame.tabIndex = -1;
    frame.sandbox = 'allow-scripts';
    frame.srcdoc = focusedDocument(source, project);
    frame.addEventListener('load', () => link.classList.add('shader-project-ready'), { once: true });
    link.append(frame);
  };

  const frames = new Map();
  const wanted = new WeakSet();
  window.addEventListener('message', (event) => {
    const message = event.data;
    if (!message || message.type !== 'portfolio-ignition' || !frames.has(message.project)) return;
    if (event.source !== frames.get(message.project).contentWindow) return;
    const link = links.find((item) => item.dataset.projectShader === message.project);
    if (link instanceof HTMLButtonElement) link.click();
    else if (link) location.assign(link.href);
  });

  const observer = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      const link = entry.target;
      if (entry.isIntersecting) {
        wanted.add(link);
        sourcePromise ||= fetch(sourceUrl).then((response) => {
          if (!response.ok) throw new Error(`Ignition source request failed (${response.status})`);
          return response.text();
        });
        sourcePromise.then((source) => {
          if (!link.isConnected || !wanted.has(link)) return;
          mount(link, source);
          const frame = link.querySelector('iframe');
          if (frame) frames.set(link.dataset.projectShader, frame);
        }).catch((error) => console.error('Could not load the verified ignition button source:', error));
      } else {
        wanted.delete(link);
        const frame = link.querySelector('iframe');
        if (frame) {
          frames.delete(link.dataset.projectShader);
          frame.remove();
          link.classList.remove('shader-project-ready');
        }
      }
    }
  }, { rootMargin: '240px 0px', threshold: 0.01 });

  links.forEach((link) => observer.observe(link));
})();
