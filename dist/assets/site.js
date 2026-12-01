const menu=document.querySelector('.menu');const nav=document.querySelector('nav');menu.addEventListener('click',()=>{const open=menu.getAttribute('aria-expanded')!=='true';menu.setAttribute('aria-expanded',String(open));nav.classList.toggle('open',open);menu.textContent=open?'Close':'Menu'});document.addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('open')){menu.setAttribute('aria-expanded','false');nav.classList.remove('open');menu.textContent='Menu';menu.focus()}});

const gallery=document.querySelector('.gallery-carousel');
if(gallery){
 const viewport=gallery.querySelector('.gallery-window');
 const photos=Array.from(gallery.querySelectorAll('.hair-detail'));
 const reduced=matchMedia('(prefers-reduced-motion: reduce)');
 let frame=0,last=0,angle=0,visible=false,radius=0,depth=0;
 function render(){
  if(reduced.matches)return;
  photos.forEach((photo,index)=>{
   const theta=angle+(index/photos.length)*Math.PI*2;
   const x=Math.sin(theta)*radius;
   const z=Math.cos(theta)*depth;
   const turn=-Math.sin(theta)*34;
   photo.style.transform=`translate(-50%,-50%) translate3d(${x}px,0,${z}px) rotateY(${turn}deg)`;
   photo.style.opacity=String(.72+.28*((Math.cos(theta)+1)/2));
  });
 }
 function measure(){const width=viewport.clientWidth;radius=Math.min(width*.31,440);depth=width<680?130:250;render();}
 function tick(now){
  const elapsed=last?Math.min(60,now-last):0;last=now;
  angle=(angle-elapsed*(Math.PI*2/36000))%(Math.PI*2);
  render();frame=requestAnimationFrame(tick);
 }
 function sync(){
  cancelAnimationFrame(frame);frame=0;last=0;
  gallery.dataset.curved=String(!reduced.matches);
  gallery.dataset.orbit=String(!reduced.matches);
  if(reduced.matches){photos.forEach(p=>{p.style.removeProperty('transform');p.style.removeProperty('opacity');});return;}
  measure();
  if(visible&&!document.hidden)frame=requestAnimationFrame(tick);
 }
 new ResizeObserver(measure).observe(viewport);
 new IntersectionObserver(entries=>{visible=entries[0].isIntersecting;sync();},{rootMargin:'100px'}).observe(gallery);
 reduced.addEventListener('change',sync);
 document.addEventListener('visibilitychange',sync);
 sync();
}

// Tap or use the keyboard to inspect the original photograph.
const viewer=document.querySelector('.photo-viewer');
const viewerImage=viewer.querySelector('img');
const zoomButton=viewer.querySelector('.photo-zoom');
let photoTrigger=null;
function setPhotoZoom(zoom){viewer.classList.toggle('is-zoomed',zoom);zoomButton.setAttribute('aria-pressed',String(zoom));zoomButton.textContent=zoom?'Zoom out':'Zoom in';}
function openPhoto(photo){
 photoTrigger=photo;setPhotoZoom(false);
 viewerImage.src=photo.currentSrc||photo.src;viewerImage.alt=photo.alt;
 viewer.querySelector('.photo-viewer-caption').textContent=photo.alt;
 viewer.showModal();document.documentElement.classList.add('photo-viewer-open');
}
document.querySelectorAll('main img[role="button"]').forEach(photo=>{
 photo.addEventListener('click',()=>openPhoto(photo));
 photo.addEventListener('keydown',event=>{if(event.key==='Enter'||event.key===' '){event.preventDefault();openPhoto(photo);}});
});
viewer.querySelector('.photo-close').addEventListener('click',()=>viewer.close());
zoomButton.addEventListener('click',()=>setPhotoZoom(!viewer.classList.contains('is-zoomed')));
viewer.addEventListener('click',event=>{if(event.target===viewer)viewer.close();});
viewer.addEventListener('close',()=>{document.documentElement.classList.remove('photo-viewer-open');viewerImage.removeAttribute('src');photoTrigger?.focus({preventScroll:true});});
