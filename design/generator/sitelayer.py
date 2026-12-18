# -*- coding: utf-8 -*-
# Site layer for the static markup (not used on the Claude Design canvas): extra CSS + main.js.

SITE_CSS = r"""
/* ================= site layer: верстка ================= */
html.lenis,html.lenis body{height:auto}
.lenis.lenis-smooth{scroll-behavior:auto!important}
.lenis.lenis-smooth [data-lenis-prevent]{overscroll-behavior:contain}
.lenis.lenis-stopped{overflow:clip}

/* стрілки та іконки в посиланнях — рівно по центру рядка */
.ar{display:inline-flex;align-items:center;justify-content:center;line-height:0;flex:none}
.ar svg{display:block}
.lnk{line-height:1.3}
.btn .ic{flex:none}

/* ховери */
.hl,.nl,.hd{transition:color .3s}
.hl:hover{color:#C5E07A!important}
.nl:hover{color:#3C611B!important}
.hd:hover{color:#4E7A25!important}
.tel,.tel-d{transition:color .3s}
.tel .tel-i,.tel-d .tel-i{transition:background-color .35s,color .35s,box-shadow .35s,transform .6s cubic-bezier(.16,1,.3,1)}
.tel:hover{color:#3C611B!important}
.tel:hover .tel-i{background:#4E7A25;color:#FFFFFF!important;box-shadow:inset 0 0 0 1px #4E7A25!important;transform:rotate(-14deg)}
.tel-d:hover{color:#C5E07A!important}
.tel-d:hover .tel-i{background:#C5E07A;color:#102218!important;box-shadow:inset 0 0 0 1px #C5E07A!important;transform:rotate(-14deg)}
.msg{transition:background-color .3s,color .3s,box-shadow .3s,transform .45s cubic-bezier(.16,1,.3,1)!important}
.msg-d:hover{background:#C5E07A;color:#102218!important;box-shadow:inset 0 0 0 1px #C5E07A!important}
.msg-l:hover{background:#13180F;color:#F3EFE6!important;box-shadow:inset 0 0 0 1px #13180F!important}
.lang-a{transition:background-color .3s,color .3s}
.lang-a:hover{background:rgba(197,224,122,.22)}
.ni>a{transition:color .3s}

/* заголовки секцій: поява рядками, як у банері */
.wm{display:inline-block;vertical-align:baseline;padding-bottom:.22em;margin-bottom:-.22em;clip-path:inset(-.6em -.4em 0 -.4em)}
h1 span[style*="1.14em"],h2 span[style*="1.14em"]{line-height:.88}
h1 span[style*="1.14em"] .wm,h2 span[style*="1.14em"] .wm{padding-bottom:.34em;margin-bottom:-.34em}
.wm>span{display:inline-block;transform:translateY(130%);transition:transform 1.15s cubic-bezier(.16,1,.3,1);transition-delay:calc(var(--l,0) * 110ms)}
.rv-in .wm>span{transform:none}

/* поява блоків при прокрутці (JS, IntersectionObserver) */
.js .sr,.js .sr2{opacity:0;transform:translateY(36px);transition:opacity 1s cubic-bezier(.16,1,.3,1),transform 1.2s cubic-bezier(.16,1,.3,1);transition-delay:var(--rd,0ms)}
.js .sr.in,.js .sr2.in{opacity:1;transform:none}
.js .sr-clip{clip-path:inset(9% 6% 9% 6% round 56px);transition:clip-path 1.6s cubic-bezier(.16,1,.3,1)}
.js .sr-clip.in{clip-path:inset(0 0 0 0 round 36px)}
.px img{will-change:transform}
@media (prefers-reduced-motion:reduce){.js .sr,.js .sr2{opacity:1!important;transform:none!important}.js .sr-clip{clip-path:none!important}.wm>span{transform:none!important}}

/* маніфест: заливка рядок за рядком */
.fill-text .fw{color:transparent!important;-webkit-background-clip:text;background-clip:text;background-image:linear-gradient(90deg,var(--fc,#13180F) 0 50%,rgba(19,24,15,.16) 50% 100%);background-size:200% 100%;background-repeat:no-repeat;background-position:100% 0}

/* стаціонар: горизонтальна галерея гортається скролом сторінки */
.hpin.on .hpin-in{position:sticky;top:var(--pt,96px)}
.hpin.on .zm{height:max(220px,min(clamp(320px,30vw,560px),calc(100vh - 340px)))!important}
.hpin.on [data-track="gal"]{overflow-x:hidden!important;scroll-snap-type:none!important;scroll-behavior:auto!important}

/* відгуки: нескінченна карусель */
.rv-on{overflow:hidden!important;scroll-snap-type:none!important;scroll-behavior:auto!important;cursor:grab;user-select:none;-webkit-user-select:none;touch-action:pan-y}
.rv-on.drag{cursor:grabbing}
.rv-on img{pointer-events:none;-webkit-user-drag:none}
.rv-rail{flex:none;display:flex;align-items:stretch;gap:16px;will-change:transform}
.rv-rail>*{flex:none}

/* плаваюча кнопка «вгору» */
.totop{position:fixed;right:clamp(16px,2vw,32px);bottom:clamp(16px,2vw,32px);z-index:90;width:56px;height:56px;border:0;border-radius:50%;background:#102218;color:#C5E07A;display:grid;place-items:center;box-shadow:0 18px 40px -18px rgba(16,34,24,.7);opacity:0;visibility:hidden;transform:translateY(16px) scale(.9);transition:opacity .4s,visibility .4s,transform .6s cubic-bezier(.16,1,.3,1),background-color .3s,color .3s}
.totop.show{opacity:1;visibility:visible;transform:none}
.totop:hover{background:#C5E07A;color:#102218}
.totop svg{transition:transform .5s cubic-bezier(.16,1,.3,1)}
.totop:hover svg{transform:translateY(-3px)}
.totop .tt-ring{position:absolute;inset:0;transform:rotate(-90deg)}
.totop .tt-ring circle{fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;opacity:.9}

/* мобільне меню */
.show-s{display:none!important}
.show-s-i{display:none}
/* ТЗ_1: маршрут, месенджери, ліцензія, документи спеціалістів */
.route-pill{transition:box-shadow .3s}
.route-pill .rp-cta{transition:background .3s}
.route-pill:hover .rp-cta{background:#3C611B!important}
.route-pill .ar,.map-route .ic{display:inline-grid;place-items:center;transition:transform .35s cubic-bezier(.16,1,.3,1)}
.route-pill:hover .ar,.map-route:hover .ic{transform:translate(2px,-2px)}
.lic-link:hover,.lic-foot:hover{color:#3C611B}
.lic-foot:hover{color:#E6EBDA}
.dd-th{transition:transform .35s cubic-bezier(.16,1,.3,1)}
.dd:hover .dd-th{transform:rotate(0deg) translateY(-2px)!important}
.dd-btn .ar{display:inline-grid;transition:transform .35s cubic-bezier(.16,1,.3,1)}
.dd-btn:hover .ar{transform:translateX(4px)}
.doc-h .dd{margin-top:4px}
@media (max-width:1240px){.hdr-msg{display:none!important}}
@media (max-width:760px){
  .show-s-i{display:inline}
  .route-pill{gap:8px!important;padding:6px 6px 6px 8px!important}
  .route-pill .rp-cta{height:32px!important;padding:0 4px 0 12px!important;font-size:12.5px!important}
  .map-route{left:12px!important;bottom:12px!important;height:48px!important;padding-left:18px!important}
  .map-route .ic{width:34px!important;height:34px!important}
  .team6{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:20px 12px!important}
  .team6 .zm{border-radius:20px!important}
  .team6 span[style*="font-size: 22px"]{font-size:18px!important}
  .dd{padding:10px 14px 10px 14px!important;gap:12px!important}
  .dd-th{width:38px!important;height:50px!important}
  .dd-btn{font-size:14px!important}
}
.mnav{visibility:hidden;opacity:0;transform:translateY(-14px);transition:opacity .35s,transform .55s cubic-bezier(.16,1,.3,1),visibility .35s}
.mnav.open{visibility:visible;opacity:1;transform:none}
.mnav details[open] .pl{transform:rotate(45deg);background:#4E7A25!important;color:#fff!important}
.mnav .mn-link{transition:color .3s}
.mnav .mn-link:hover{color:#3C611B!important}
html.menu-open{overflow:hidden}

/* однаковий фон у сусідніх блоків — менший відступ */
.tight{padding-top:clamp(24px,3vw,56px)!important}

/* крапки слайдера блогу (лише мобільний) */
.bs-dots{display:none;justify-content:center;gap:8px;margin-top:20px}
.bs-dots button{width:8px;height:8px;border-radius:4px;border:0;padding:0;background:rgba(19,24,15,.2);cursor:pointer;transition:width .4s cubic-bezier(.16,1,.3,1),background-color .4s}
.bs-dots button.on{width:26px;background:#4E7A25}

/* перегляд фото (лайтбокс) */
img[data-zoom],[data-zoom-open]{cursor:zoom-in}
.zm:has(> img[data-zoom]){position:relative}
.zm:has(> img[data-zoom])::after{content:"";position:absolute;right:14px;top:14px;width:42px;height:42px;border-radius:50%;background:rgba(251,249,244,.92) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='18' height='18' viewBox='0 0 24 24' fill='none' stroke='%2313180F' stroke-width='1.9' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M15 3h6v6'/%3E%3Cpath d='M9 21H3v-6'/%3E%3Cpath d='M21 3l-7 7'/%3E%3Cpath d='M3 21l7-7'/%3E%3C/svg%3E") center/18px no-repeat;opacity:0;transform:scale(.85);transition:opacity .35s,transform .5s cubic-bezier(.16,1,.3,1);pointer-events:none;z-index:2}
.hv:hover .zm:has(> img[data-zoom])::after{opacity:1;transform:none}
@media (hover:none){.zm:has(> img[data-zoom])::after{opacity:1;transform:none;width:36px;height:36px;right:12px;top:12px;background-size:16px}}
.lb{position:fixed;inset:0;z-index:300;display:grid;grid-template-rows:auto minmax(0,1fr) auto;background:rgba(9,18,12,.95);color:#F3EFE6;opacity:0;visibility:hidden;transition:opacity .35s,visibility .35s}
.lb.open{opacity:1;visibility:visible}
.lb-top{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:14px clamp(14px,2vw,28px)}
.lb-count{font-size:14px;letter-spacing:.08em;color:rgba(243,239,230,.7)}
.lb-stage{position:relative;min-height:0;display:flex;align-items:center;justify-content:center;padding:0 clamp(12px,7vw,120px);touch-action:pinch-zoom;user-select:none;-webkit-user-select:none}
.lb-img{display:block;max-width:100%;max-height:100%;width:auto;height:auto;object-fit:contain;border-radius:14px;box-shadow:0 40px 90px -40px rgba(0,0,0,.8);opacity:0;transform:scale(.965);transition:opacity .35s,transform .6s cubic-bezier(.16,1,.3,1);-webkit-user-drag:none}
.lb-img.ready{opacity:1;transform:none}
.lb-btn{width:52px;height:52px;flex:none;border-radius:50%;border:1px solid rgba(243,239,230,.24);background:rgba(243,239,230,.06);color:#F3EFE6;display:grid;place-items:center;cursor:pointer;transition:background-color .3s,color .3s,border-color .3s}
.lb-btn:hover{background:#C5E07A;border-color:#C5E07A;color:#102218}
.lb-btn:focus-visible{outline:2px solid #C5E07A;outline-offset:3px}
.lb-prev,.lb-next{position:absolute;top:50%;transform:translateY(-50%);z-index:2}
.lb-prev{left:clamp(10px,2vw,32px)}
.lb-next{right:clamp(10px,2vw,32px)}
.lb.single .lb-prev,.lb.single .lb-next,.lb.single .lb-count{visibility:hidden}
.lb-cap{min-height:24px;padding:14px 20px calc(18px + env(safe-area-inset-bottom));text-align:center;font-size:15px;line-height:1.4;color:rgba(243,239,230,.85)}
html.lb-open{overflow:hidden}
@media (max-width:760px){
  .lb-stage{padding:0 10px}
  .lb-prev,.lb-next{top:auto;bottom:-62px;transform:none;width:46px;height:46px}
  .lb-prev{left:20px}.lb-next{right:20px}
  .lb-cap{padding-left:80px;padding-right:80px;min-height:64px;display:flex;align-items:center;justify-content:center}
}

/* карта */
.map-frame{display:block;width:100%;border:0;background:#E6EBDA}

/* форми */
.sel{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='14' height='14' viewBox='0 0 24 24' fill='none' stroke='%2313180F' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E")!important;background-repeat:no-repeat!important;background-position:right 18px center!important;padding-right:46px!important}
.sel-d{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='14' height='14' viewBox='0 0 24 24' fill='none' stroke='%23F3EFE6' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E")!important}
.sel-d option{color:#13180F}

/* сітки з тонкими лініями: кількість колонок ділить кількість карток — без порожніх сірих клітинок */
.hg-8,.hg-4{grid-template-columns:repeat(4,minmax(0,1fr))!important}
.hg-3{grid-template-columns:repeat(3,minmax(0,1fr))!important}
@media (max-width:1280px){.hg-8,.hg-4{grid-template-columns:repeat(2,minmax(0,1fr))!important}}
@media (max-width:900px){.hg-3{grid-template-columns:minmax(0,1fr)!important}}

/* картки лікарів: фото ліворуч (2/5), текст праворуч; на сторінці лікарів — по 2 в ряд */
.doc-h{grid-template-columns:minmax(0,2fr) minmax(0,3fr)!important}
.doc-grid{grid-template-columns:repeat(2,minmax(0,1fr))!important}
@media (max-width:1099px){.doc-grid{grid-template-columns:minmax(0,1fr)!important}}
@media (max-width:560px){.doc-h{grid-template-columns:minmax(0,1fr)!important}.doc-ph{min-height:0!important;aspect-ratio:1 / 1}}

/* картки контактів: 4 в ряд на широких екранах, 2×2 нижче, 1 колонка на телефоні */
.g4c{grid-template-columns:repeat(4,minmax(0,1fr))!important}
.g4c a,.g4c span{overflow-wrap:anywhere}
@media (max-width:1599px){.g4c{grid-template-columns:repeat(2,minmax(0,1fr))!important}}
@media (max-width:760px){.g4c{grid-template-columns:minmax(0,1fr)!important;gap:10px!important}}

/* фотогалерея з 6 фото: на десктопі рівно 2 рядки (велике фото 2×2 + 5 менших, одне з них широке) */
.bento6{grid-template-columns:repeat(5,minmax(0,1fr))!important;grid-template-rows:repeat(2,clamp(260px,18vw,360px))!important;grid-auto-rows:auto!important}
.bento6>*{min-height:0!important}
.bento6>:nth-child(1){grid-column:span 2!important;grid-row:span 2!important}
.bento6>:nth-child(5){grid-column:span 2!important}
@media (max-width:1100px){
  .bento6{grid-template-columns:repeat(3,minmax(0,1fr))!important;grid-template-rows:none!important;grid-auto-rows:240px!important}
  .bento6>:nth-child(5){grid-column:auto!important}
}
@media (max-width:760px){
  .bento6{grid-template-columns:repeat(2,minmax(0,1fr))!important;grid-auto-rows:168px!important;gap:10px!important}
  .bento6>:nth-child(1){grid-column:span 2!important;grid-row:span 1!important}
  .bento6>:nth-child(1),.bento6>:nth-child(6){grid-column:span 2!important}
  .bento6 figcaption{left:10px!important;bottom:10px!important;padding:6px 11px!important;font-size:12.5px!important}
  .bento6>*{border-radius:20px!important}
}

/* consult: значок між колонками не заходить на поля форми */
@media (min-width:1241px){
  .lf-box>form.lf-pane{padding-left:clamp(100px,7.4vw,130px)!important}
  .lf-box>.lf-pane:first-child{padding-right:clamp(100px,7.4vw,130px)!important}
}
@media (max-width:900px){
  .stk{position:static!important;top:auto!important}
  .stk+.stk{margin-top:0}
}
@media (max-width:760px){
  :root{--sk:.6;--ck:.72;--gk:.72}
  /* цифри в банері — 2 колонки */
  .hero-stats{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:22px 16px!important}
  .hero-stats>div{padding-top:18px!important;gap:8px!important}
  .hero-stats>div>p:first-child{font-size:46px!important}
  .hero-stats>div>p:last-child{font-size:14px!important}
  .g2m{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:10px!important}
  .g2m>:last-child:nth-child(odd){grid-column:span 2}
  /* «Усі …» — повноцінні кнопки */
  .lnk-all{display:flex!important;width:100%;justify-content:space-between;align-items:center;height:58px;padding:0 8px 0 22px;border-radius:999px;box-shadow:inset 0 0 0 1.5px rgba(19,24,15,.2);font-size:16px!important;line-height:1.2}
  .lnk-all.on-dark{box-shadow:inset 0 0 0 1.5px rgba(243,239,230,.3)}
  .lnk-all .ar{width:42px;height:42px;border-radius:50%;background:#13180F;color:#C5E07A!important}
  .lnk-all.on-dark .ar{background:#C5E07A;color:#102218!important}
  .more-bottom .more-top{display:flex!important;flex-direction:column!important;align-items:stretch!important;gap:12px!important}
  .more-bottom .more-top>.btn{width:100%;justify-content:space-between}
  /* why — 2 колонки */
  .why-grid{grid-template-columns:repeat(2,minmax(0,1fr))!important;border-radius:22px!important}
  .wb{padding:16px 14px 18px!important;gap:14px!important}
  .wb .wi{width:46px!important;height:46px!important;border-radius:14px!important}
  .wb .wi svg{width:30px;height:30px}
  .wb h3{font-size:17px!important;line-height:1.2!important}
  .wb p{font-size:13.5px!important;line-height:1.45!important}
  .wb>div:last-child{gap:6px!important}
  /* consult — на всю ширину */
  .lf-wrap{padding-left:0!important;padding-right:0!important}
  .lf-box{border-radius:0!important;box-shadow:none!important}
  .lf-pane{padding:36px 20px!important;gap:22px!important}
  /* steps — компактні картки */
  .st-list{gap:12px!important}
  .st-card{padding:18px!important;gap:16px!important;border-radius:26px!important}
  .st-txt{min-height:0!important;gap:12px!important}
  .st-txt>div:last-child{gap:8px!important}
  .st-txt h3{font-size:26px!important}
  .st-txt p{font-size:15px!important;line-height:1.5!important}
  .st-txt span{font-size:13px!important}
  .st-img{height:170px!important;border-radius:18px!important}
  /* галерея: стрілки праворуч, посилання — під слайдером */
  .gal-ctrl{justify-content:flex-end!important;margin-top:28px!important}
  .gal-ctrl button{width:50px!important;height:50px!important}
  /* компактніші картки */
  .tm-ph{aspect-ratio:1 / 1!important;border-radius:24px!important}
  .card-up{border-radius:24px!important}
  /* «Коли телефонувати 103» */
  .danger-box{gap:18px!important;border-radius:24px!important}
  .danger-box h3{font-size:22px!important;line-height:1.2!important}
  .danger-box>div{gap:14px!important}
  .danger-chip{height:auto!important;min-height:38px;padding:8px 14px!important;border-radius:16px!important;font-size:14px!important;line-height:1.35}
  .btn-103{width:100%;justify-content:center;height:58px!important;font-size:17px!important}
  /* склад крапельниці — 2 колонки */
  .comp-list{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:16px;border-bottom:0!important}
  .comp-item{flex-direction:column;gap:12px!important;padding:18px 0 6px!important}
  .comp-item>span{width:46px!important;height:46px!important;border-radius:14px!important}
  .comp-item>span svg{width:30px;height:30px}
  .comp-item h3{font-size:17px!important;line-height:1.2}
  .comp-item p{font-size:13.5px!important;line-height:1.45!important}
  /* блог — слайдер */
  .bslide{display:flex!important;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;gap:14px!important;margin-left:-20px;margin-right:-20px;padding:0 20px;scroll-padding-left:20px;scrollbar-width:none;overscroll-behavior-x:contain}
  .bslide::-webkit-scrollbar{display:none}
  .bslide>*{flex:0 0 84%;min-width:0;scroll-snap-align:start}
  .bs-cert>*{flex-basis:64%!important}
  .tm-slide>*{flex-basis:82%!important}
  .bs-dots{display:flex!important}
  .show-s{display:flex!important}
  .ubar{flex-wrap:nowrap!important;gap:12px!important;min-height:42px!important}
  .ubar-t{min-width:0;font-size:12.5px;gap:10px!important;white-space:nowrap}
  .ubar-t .pulse{flex:none}
  .hdr-in{min-height:68px!important;gap:10px!important}
  .hdr-logo{height:36px!important}
  .burger{width:46px!important;height:46px!important;padding:0!important;justify-content:center!important}
  #hero-title{font-size:min(44px,11.2vw)!important}
  .hero-pill{font-size:13px!important;line-height:1.35;padding:8px 14px 8px 8px!important;border-radius:20px!important}
  .row-head{flex-direction:column!important;align-items:flex-start!important;gap:10px!important}
  .row-head>*{max-width:100%}
  .eb{line-height:1.35!important}
  .btn-g,.btn-l,.btn-o{max-width:100%;white-space:normal!important;line-height:1.2;text-align:left}
  .cta-strip>div:last-child{width:100%}
  .cta-strip{padding:20px 18px!important;gap:18px!important}
  .cta-strip>div:last-child>.btn-g,.cta-strip>div:last-child>.btn-l{width:100%;justify-content:space-between;gap:12px!important;padding-left:20px!important;padding-right:8px!important;font-size:15px!important}
  .cta-strip .btn-g .ic,.cta-strip .btn-l .ic{width:42px!important;height:42px!important}
  .tight{padding-top:8px!important}
  .totop{width:48px;height:48px;bottom:88px;right:14px}
  .lf-btn{width:100%;font-size:15px!important;padding-left:22px!important;gap:12px!important}
  .lf-who{flex-wrap:wrap}
  .lf-who>p{flex:1 1 200px}
  .sel{font-size:16px!important;padding-left:16px!important;padding-right:40px!important;background-position:right 14px center!important}
  .cta-eb{font-size:12px!important;letter-spacing:.1em!important;column-gap:10px!important}
  .ftr{padding-bottom:112px!important}
  .map-frame{min-height:340px}
  .dl-row{grid-template-columns:1fr!important;gap:4px!important}
}
"""

LENIS_NOTE = '// Lenis 1.3.31 (MIT) — https://github.com/darkroomengineering/lenis\n'

MAIN_JS = r"""/* RECOVERY — скрипти верстки.
   Плавний скрол (Lenis), поява заголовків, заливка маніфесту, галерея стаціонару на скрол,
   карусель відгуків, мобільне меню, кнопка «вгору». Без залежностей, окрім lenis.min.js. */
(function () {
  'use strict';
  var doc = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var mqMobile = window.matchMedia('(max-width: 760px)');
  var mqPin = window.matchMedia('(min-width: 901px)');
  var HEADER_OFFSET = function () { var h = document.querySelector('header'); return h ? h.getBoundingClientRect().height + 12 : 90; };

  /* ---------- плавний скрол ---------- */
  var lenis = null;
  if (!reduce && window.Lenis) {
    lenis = new window.Lenis({ duration: 1.15, easing: function (t) { return Math.min(1, 1.001 - Math.pow(2, -10 * t)); }, smoothWheel: true });
    (function raf(time) { lenis.raf(time); requestAnimationFrame(raf); })(performance.now());
  }
  function scrollToY(y, immediate) {
    if (lenis) lenis.scrollTo(y, { immediate: !!immediate });
    else window.scrollTo({ top: y, behavior: immediate || reduce ? 'auto' : 'smooth' });
  }
  function onScroll(fn) { if (lenis) lenis.on('scroll', fn); window.addEventListener('scroll', fn, { passive: true }); }

  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#"]');
    if (!a) return;
    var id = a.getAttribute('href');
    if (id.length < 2) { e.preventDefault(); return; }
    var el = document.getElementById(id.slice(1));
    if (!el) return;
    e.preventDefault();
    closeMenu();
    scrollToY(el.getBoundingClientRect().top + window.scrollY - (id === '#top' ? 0 : HEADER_OFFSET()));
    history.replaceState(null, '', id);
  });

  /* ---------- заголовки секцій: рядками, як у банері ---------- */
  function splitWords(root, cls) {
    var words = [];
    (function walk(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var parts = n.textContent.split(/(\s+)/);
          var frag = document.createDocumentFragment();
          parts.forEach(function (p) {
            if (!p) return;
            if (/^\s+$/.test(p)) { frag.appendChild(document.createTextNode(' ')); return; }
            var w = document.createElement('span');
            if (cls === 'wm') { w.className = 'wm'; var i = document.createElement('span'); i.textContent = p; w.appendChild(i); }
            else { w.className = cls; w.textContent = p; }
            frag.appendChild(w); words.push(w);
          });
          n.parentNode.replaceChild(frag, n);
        } else if (n.nodeType === 1 && n.tagName !== 'BR' && n.tagName !== 'svg') walk(n);
      });
    })(root);
    return words;
  }
  function lineIndex(words) {
    var tops = [], idx = [];
    words.forEach(function (w) {
      var t = Math.round(w.getBoundingClientRect().top);
      var k = tops.findIndex(function (x) { return Math.abs(x - t) < 6; });
      if (k < 0) { tops.push(t); k = tops.length - 1; }
      idx.push(k);
    });
    return idx;
  }
  var heads = Array.prototype.slice.call(document.querySelectorAll('main h2, .page > section h2, .page section h1, [data-reveal]'))
    .filter(function (h) { return !h.closest('header, footer, .mnav, .hero-h1') && !h.querySelector('.ln'); });
  if (!reduce && 'IntersectionObserver' in window) {
    var headSets = heads.map(function (h) {
      h.classList.remove('sr', 'sr2');
      return { el: h, words: splitWords(h, 'wm') };
    });
    var setLines = function () {
      headSets.forEach(function (s) { lineIndex(s.words).forEach(function (l, i) { s.words[i].firstChild.style.setProperty('--l', l); }); });
    };
    setLines();
    var io = new IntersectionObserver(function (ents) {
      ents.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('rv-in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -12% 0px' });
    headSets.forEach(function (s) { io.observe(s.el); });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(setLines);
  }

  /* ---------- поява блоків (замість CSS scroll-timeline — однаково в усіх браузерах) ---------- */
  var revealEls = Array.prototype.slice.call(document.querySelectorAll('.sr, .sr2, .sr-clip'));
  var settle = function (el) { el.classList.remove('sr', 'sr2', 'sr-clip', 'in'); el.style.removeProperty('--rd'); };
  if (reduce || !('IntersectionObserver' in window)) revealEls.forEach(settle);
  else {
    var rio = new IntersectionObserver(function (ents) {
      var batch = ents.filter(function (en) { return en.isIntersecting; }).map(function (en) { return en.target; });
      batch.sort(function (a, b) { var ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect(); return (ra.top - rb.top) || (ra.left - rb.left); });
      batch.forEach(function (el, i) {
        var d = Math.min(i, 5) * 90;
        el.style.setProperty('--rd', d + 'ms');
        el.classList.add('in');
        rio.unobserve(el);
        setTimeout(function () { settle(el); }, 1700 + d);
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    revealEls.forEach(function (el) { rio.observe(el); });
  }

  /* ---------- паралакс, зум банера, прогрес у шапці ---------- */
  var pxEls = Array.prototype.slice.call(document.querySelectorAll('.px img'));
  var heroZoom = document.querySelector('.hero-zoom');
  var progs = Array.prototype.slice.call(document.querySelectorAll('.prog'));
  var motion = function () {
    var y = window.scrollY, vh = window.innerHeight, max = document.documentElement.scrollHeight - vh;
    progs.forEach(function (p) { p.style.transform = 'scaleX(' + (max > 0 ? Math.min(1, y / max) : 0).toFixed(4) + ')'; });
    if (reduce) return;
    if (heroZoom && y < 1400) heroZoom.style.transform = 'scale(' + (1 + 0.12 * Math.min(1, y / 1100)).toFixed(4) + ')';
    pxEls.forEach(function (img) {
      var r = img.parentNode.getBoundingClientRect();
      if (r.bottom < -50 || r.top > vh + 50) return;
      var p = Math.min(1, Math.max(0, (vh - r.top) / (vh + r.height)));
      img.style.transform = 'translateY(' + (-6 + 12 * p).toFixed(2) + '%) scale(1.14)';
    });
  };
  onScroll(motion);
  window.addEventListener('resize', motion);
  motion();

  /* ---------- карта: перезавантажити, якщо ширина суттєво змінилась (поворот екрана тощо) ---------- */
  document.querySelectorAll('.map-frame').forEach(function (f) {
    var w0 = f.getBoundingClientRect().width, t = null;
    window.addEventListener('resize', function () {
      clearTimeout(t);
      t = setTimeout(function () {
        var w = f.getBoundingClientRect().width;
        if (Math.abs(w - w0) > 120) { w0 = w; var s = f.src; f.src = 'about:blank'; f.src = s; }
      }, 500);
    });
  });

  /* ---------- маніфест: заливка рядок за рядком ---------- */
  document.querySelectorAll('.fill-text').forEach(function (p) {
    if (reduce) return;
    var words = splitWords(p, 'fw');
    var lines = [];
    var layout = function () {
      lines = [];
      var pr = p.getBoundingClientRect();
      var map = {};
      words.forEach(function (w) {
        var r = w.getBoundingClientRect();
        var key = Math.round(r.top - pr.top);
        var k = Object.keys(map).find(function (x) { return Math.abs(x - key) < 8; });
        if (k === undefined) { map[key] = { words: [], left: Infinity, right: -Infinity }; k = key; }
        var L = map[k];
        L.words.push({ el: w, l: r.left - pr.left, w: r.width });
        L.left = Math.min(L.left, r.left - pr.left); L.right = Math.max(L.right, r.right - pr.left);
        w.style.setProperty('--fc', getComputedStyle(w.parentNode).color);
      });
      Object.keys(map).sort(function (a, b) { return a - b; }).forEach(function (k) { lines.push(map[k]); });
      paint();
    };
    var paint = function () {
      var r = p.getBoundingClientRect(), vh = window.innerHeight;
      // прогрес: від появи нижнього краю абзацу на 85% висоти екрана до верхнього краю на 30%
      var start = vh * 0.88, end = vh * 0.30 - r.height * 0.35;
      var prog = Math.min(1, Math.max(0, (start - r.top) / (start - end)));
      var n = lines.length;
      lines.forEach(function (L, i) {
        var lp = Math.min(1, Math.max(0, prog * n - i));
        var x = L.left + (L.right - L.left) * lp;
        L.words.forEach(function (o) {
          var wp = Math.min(1, Math.max(0, (x - o.l) / o.w));
          o.el.style.backgroundPosition = (100 - wp * 100) + '% 0';
        });
      });
    };
    layout();
    onScroll(paint);
    window.addEventListener('resize', layout);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(layout);
  });

  /* ---------- стаціонар: галерея гортається скролом ---------- */
  document.querySelectorAll('.hpin').forEach(function (pin) {
    var inner = pin.querySelector('.hpin-in');
    var track = pin.querySelector('[data-track]');
    if (!inner || !track) return;
    var dist = 0, top = 96;
    var measure = function () {
      if (!mqPin.matches || reduce) { pin.classList.remove('on'); pin.style.height = ''; return; }
      pin.classList.add('on');
      dist = Math.max(0, track.scrollWidth - track.clientWidth);
      var ih = inner.getBoundingClientRect().height;
      top = Math.max(HEADER_OFFSET(), (window.innerHeight - ih) / 2);
      pin.style.setProperty('--pt', top + 'px');
      pin.style.height = (ih + dist) + 'px';
      update();
    };
    var update = function () {
      if (!pin.classList.contains('on')) return;
      var y = top - pin.getBoundingClientRect().top;
      track.scrollLeft = Math.min(dist, Math.max(0, y));
    };
    pin.querySelectorAll('[data-scroll]').forEach(function (b) {
      b.addEventListener('click', function (e) {
        if (!pin.classList.contains('on')) return;
        e.stopImmediatePropagation();
        var first = track.firstElementChild;
        var step = first ? first.getBoundingClientRect().width + 18 : 400;
        var y0 = window.scrollY + pin.getBoundingClientRect().top - top;
        var cur = Math.min(dist, Math.max(0, track.scrollLeft));
        var next = Math.min(dist, Math.max(0, cur + Number(b.dataset.dir) * step));
        scrollToY(y0 + next);
      }, true);
    });
    measure();
    onScroll(update);
    window.addEventListener('resize', measure);
    mqPin.addEventListener('change', measure);
    window.addEventListener('load', measure);
  });

  /* ---------- відгуки: карусель по колу ---------- */
  document.querySelectorAll('[data-track="rev"]').forEach(function (track) {
    var cards = Array.prototype.slice.call(track.children);
    var n = cards.length;
    if (n < 2) return;
    track.classList.add('rv-on');
    track.classList.remove('hs');
    var rail = document.createElement('div');
    rail.className = 'rv-rail';
    var mk = function (hidden) {
      return cards.map(function (c) {
        var k = c.cloneNode(true);
        if (hidden) { k.setAttribute('aria-hidden', 'true'); k.setAttribute('inert', ''); }
        return k;
      });
    };
    var before = mk(true), after = mk(true);
    before.concat(cards, after).forEach(function (c) { rail.appendChild(c); });
    track.appendChild(rail);
    var gap = parseFloat(getComputedStyle(track).columnGap) || 16;
    rail.style.gap = gap + 'px';
    var all = Array.prototype.slice.call(rail.children);
    var idx = n, x = 0, timer = null, hover = false, dragging = false;
    var step = function () { return all[n].getBoundingClientRect().width + gap; };
    var place = function (anim) {
      rail.style.transition = anim ? 'transform .9s cubic-bezier(.16,1,.3,1)' : 'none';
      x = -idx * step();
      rail.style.transform = 'translate3d(' + x + 'px,0,0)';
    };
    var normalize = function () {
      if (idx >= 2 * n) { idx -= n; place(false); }
      else if (idx < n) { idx += n; place(false); }
    };
    rail.addEventListener('transitionend', function (e) { if (e.target === rail) normalize(); });
    var go = function (d) { normalize(); idx += d; place(true); };
    var stop = function () { clearInterval(timer); timer = null; };
    var start = function () { stop(); if (!reduce && !hover && !dragging && !document.hidden) timer = setInterval(function () { go(1); }, 4500); };
    place(false);
    start();
    track.addEventListener('mouseenter', function () { hover = true; stop(); });
    track.addEventListener('mouseleave', function () { hover = false; start(); });
    document.addEventListener('visibilitychange', start);
    window.addEventListener('resize', function () { place(false); });
    document.querySelectorAll('[data-scroll="rev"]').forEach(function (b) {
      b.addEventListener('click', function (e) { e.stopImmediatePropagation(); go(Number(b.dataset.dir)); start(); }, true);
    });
    // перетягування мишею / пальцем
    var sx = 0, sy = 0, bx = 0, moved = false, pid = null, axis = null;
    track.addEventListener('pointerdown', function (e) {
      if (e.button !== 0) return;
      // беремо фактичну позицію (навіть посеред анімації) і зсуваємо в середню копію
      var s = step();
      var cur = new DOMMatrixReadOnly(getComputedStyle(rail).transform).m41;
      rail.style.transition = 'none';
      x = cur;
      var raw = -x / s;
      if (raw >= 2 * n - 0.5) x += n * s; else if (raw < n - 0.5) x -= n * s;
      rail.style.transform = 'translate3d(' + x + 'px,0,0)';
      idx = Math.round(-x / s);
      dragging = true; moved = false; axis = null; pid = e.pointerId;
      sx = e.clientX; sy = e.clientY; bx = x;
      stop();
    });
    track.addEventListener('pointermove', function (e) {
      if (!dragging || e.pointerId !== pid) return;
      var dx = e.clientX - sx, dy = e.clientY - sy;
      if (!axis) {
        if (Math.abs(dx) < 6 && Math.abs(dy) < 6) return;
        axis = Math.abs(dx) > Math.abs(dy) ? 'x' : 'y';
        if (axis === 'y') { dragging = false; start(); return; }
        track.setPointerCapture(pid);
        track.classList.add('drag');
      }
      moved = true;
      x = bx + dx;
      rail.style.transform = 'translate3d(' + x + 'px,0,0)';
    });
    var end = function (e) {
      if (!dragging || (e && e.pointerId !== pid)) return;
      dragging = false;
      track.classList.remove('drag');
      if (moved) {
        var s = step();
        var raw = -x / s;
        var d = raw - idx;
        idx = Math.abs(d) < 0.15 ? idx : (d > 0 ? Math.ceil(raw - 0.15) : Math.floor(raw + 0.15));
      }
      place(true);
      start();
    };
    track.addEventListener('pointerup', end);
    track.addEventListener('pointercancel', end);
    // на сенсорі браузер сам «захоплює» палець на картці; коли ми переносимо захоплення на трек,
    // картка отримує lostpointercapture (подія спливає) — це не кінець свайпу
    track.addEventListener('lostpointercapture', function (e) { if (e.target === track) end(e); });
    track.addEventListener('click', function (e) { if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; } }, true);
    track.addEventListener('dragstart', function (e) { e.preventDefault(); });
  });

  /* ---------- інші горизонтальні треки: кнопки ---------- */
  document.querySelectorAll('[data-scroll]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var track = document.querySelector('[data-track="' + btn.dataset.scroll + '"]');
      if (!track || track.classList.contains('rv-on')) return;
      var first = track.firstElementChild;
      var step = first ? first.getBoundingClientRect().width + 18 : track.clientWidth * 0.8;
      track.scrollBy({ left: Number(btn.dataset.dir) * step, behavior: 'smooth' });
    });
  });

  /* ---------- мобільне меню ---------- */
  var menu = document.getElementById('mnav');
  var openers = document.querySelectorAll('[data-menu-open]');
  function openMenu() {
    if (!menu) return;
    menu.classList.add('open');
    doc.classList.add('menu-open');
    openers.forEach(function (b) { b.setAttribute('aria-expanded', 'true'); });
    if (lenis) lenis.stop();
    var c = menu.querySelector('[data-menu-close]'); if (c) c.focus({ preventScroll: true });
  }
  function closeMenu() {
    if (!menu || !menu.classList.contains('open')) return;
    menu.classList.remove('open');
    doc.classList.remove('menu-open');
    openers.forEach(function (b) { b.setAttribute('aria-expanded', 'false'); });
    if (lenis) lenis.start();
  }
  openers.forEach(function (b) { b.addEventListener('click', openMenu); });
  if (menu) {
    menu.querySelectorAll('[data-menu-close]').forEach(function (b) { b.addEventListener('click', closeMenu); });
    menu.addEventListener('click', function (e) { var a = e.target.closest('a'); if (a && !a.getAttribute('href').startsWith('#')) closeMenu(); });
    // в акордеоні відкрита лише одна група
    menu.querySelectorAll('details').forEach(function (d) {
      d.addEventListener('toggle', function () { if (d.open) menu.querySelectorAll('details[open]').forEach(function (o) { if (o !== d) o.open = false; }); });
    });
  }
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeMenu(); });
  window.addEventListener('resize', function () { if (window.innerWidth > 1360) closeMenu(); });

  /* ---------- посилання «Усі …» на мобільному — після карток ---------- */
  var movers = Array.prototype.slice.call(document.querySelectorAll('.more-top')).map(function (el) {
    var mark = document.createComment('more-top');
    el.parentNode.insertBefore(mark, el);
    var sec = el.closest('section');
    var strip = sec && sec.querySelector('.cta-strip, .dips');
    var holder = document.createElement('div');
    holder.className = 'more-bottom';
    if (strip) { holder.style.marginTop = '28px'; strip.parentNode.insertBefore(holder, strip); }
    else if (sec) {
      var wrap = el.closest('[style*="max-width"]');
      holder.setAttribute('style', (wrap ? wrap.getAttribute('style') : '') + '; margin-top: 28px');
      sec.appendChild(holder);
    }
    return { el: el, mark: mark, holder: holder };
  });
  function placeMovers() {
    movers.forEach(function (m) {
      if (mqMobile.matches) { if (m.el.parentNode !== m.holder) m.holder.appendChild(m.el); m.holder.style.display = ''; }
      else { if (m.el.parentNode === m.holder) m.mark.parentNode.insertBefore(m.el, m.mark.nextSibling); m.holder.style.display = 'none'; }
    });
  }
  placeMovers();
  mqMobile.addEventListener('change', placeMovers);

  /* ---------- блог на мобільному — слайдер з крапками ---------- */
  document.querySelectorAll('.bslide').forEach(function (tr) {
    var items = Array.prototype.slice.call(tr.children);
    if (items.length < 2) return;
    var dots = document.createElement('div');
    dots.className = 'bs-dots';
    items.forEach(function (it, i) {
      var b = document.createElement('button');
      b.type = 'button';
      b.setAttribute('aria-label', (doc.lang === 'ru' ? 'Статья ' : 'Стаття ') + (i + 1));
      b.addEventListener('click', function () { tr.scrollTo({ left: it.offsetLeft - items[0].offsetLeft, behavior: reduce ? 'auto' : 'smooth' }); });
      dots.appendChild(b);
    });
    tr.parentNode.insertBefore(dots, tr.nextSibling);
    var bs = Array.prototype.slice.call(dots.children);
    var upd = function () {
      var step = items.length > 1 ? items[1].offsetLeft - items[0].offsetLeft : 1;
      var max = tr.scrollWidth - tr.clientWidth;
      var i = tr.scrollLeft >= max - 4 ? items.length - 1 : Math.round(tr.scrollLeft / step);
      bs.forEach(function (b, k) { b.classList.toggle('on', k === i); });
    };
    tr.addEventListener('scroll', upd, { passive: true });
    window.addEventListener('resize', upd);
    upd();
  });

  /* ---------- сусідні блоки з однаковим фоном ---------- */
  (function () {
    var root = document.querySelector('.page');
    if (!root) return;
    var rootBg = getComputedStyle(root).backgroundColor;
    var bg = function (el) { var c = getComputedStyle(el).backgroundColor; return (c === 'rgba(0, 0, 0, 0)' || c === 'transparent') ? rootBg : c; };
    root.querySelectorAll('section').forEach(function (s) {
      var prev = s.previousElementSibling;
      if (!prev || prev.tagName !== 'SECTION' || s.parentNode !== prev.parentNode) return;
      if (s.id === 'consult' || prev.id === 'consult') return; // consult — повноширинна картка зі своїм фоном
      if (bg(prev) === bg(s) && !s.style.borderRadius && !prev.style.borderRadius) {
        var before = parseFloat(getComputedStyle(s).paddingTop);
        s.classList.add('tight');
        // клас лише зменшує відступ: якщо в секції він і так менший — прибираємо
        if (parseFloat(getComputedStyle(s).paddingTop) >= before) s.classList.remove('tight');
      }
    });
  })();

  /* ---------- перегляд фото: галереї, дипломи, сертифікати ---------- */
  (function () {
    var zoomImgs = Array.prototype.slice.call(document.querySelectorAll('img[data-zoom]'));
    if (!zoomImgs.length) return;
    var ua = doc.lang !== 'ru';
    var svg = function (d) { return '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + d + '</svg>'; };
    var lb = document.createElement('div');
    lb.className = 'lb';
    lb.setAttribute('role', 'dialog');
    lb.setAttribute('aria-modal', 'true');
    lb.setAttribute('aria-label', ua ? 'Перегляд фото' : 'Просмотр фото');
    lb.setAttribute('data-lenis-prevent', '');
    lb.innerHTML =
      '<div class="lb-top"><span class="lb-count" aria-live="polite"></span>' +
      '<button type="button" class="lb-btn lb-close" aria-label="' + (ua ? 'Закрити' : 'Закрыть') + '">' + svg('<path d="M18 6 6 18"/><path d="m6 6 12 12"/>') + '</button></div>' +
      '<div class="lb-stage"><button type="button" class="lb-btn lb-prev" aria-label="' + (ua ? 'Попереднє фото' : 'Предыдущее фото') + '">' + svg('<path d="M19 12H5"/><path d="m12 19-7-7 7-7"/>') + '</button>' +
      '<img class="lb-img" alt="" draggable="false">' +
      '<button type="button" class="lb-btn lb-next" aria-label="' + (ua ? 'Наступне фото' : 'Следующее фото') + '">' + svg('<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>') + '</button></div>' +
      '<p class="lb-cap"></p>';
    document.body.appendChild(lb);
    var lbImg = lb.querySelector('.lb-img'), cap = lb.querySelector('.lb-cap'), cnt = lb.querySelector('.lb-count');
    var stage = lb.querySelector('.lb-stage'), btnClose = lb.querySelector('.lb-close');
    var list = [], cur = 0, opener = null;
    var groupOf = function (name) {
      var seen = {};
      return zoomImgs.filter(function (im) {
        if (im.getAttribute('data-zoom') !== name || im.closest('[aria-hidden="true"]')) return false;
        var s = im.currentSrc || im.src;
        if (seen[s]) return false;
        seen[s] = 1; return true;
      });
    };
    var captionOf = function (im) {
      var fc = im.closest('figure') && im.closest('figure').querySelector('figcaption');
      var t = fc ? (fc.querySelector('span') || fc).textContent : im.alt;
      return (t || '').trim();
    };
    var show = function (i) {
      cur = (i + list.length) % list.length;
      var im = list[cur];
      lbImg.classList.remove('ready');
      var src = im.currentSrc || im.src;
      lbImg.onload = function () { lbImg.classList.add('ready'); };
      lbImg.src = src;
      if (lbImg.complete && lbImg.naturalWidth) requestAnimationFrame(function () { lbImg.classList.add('ready'); });
      lbImg.alt = im.alt || '';
      cap.textContent = captionOf(im);
      cnt.textContent = (cur + 1) + ' / ' + list.length;
      [1, -1].forEach(function (d) { var n = list[(cur + d + list.length) % list.length]; if (n) { var p = new Image(); p.src = n.currentSrc || n.src; } });
    };
    var open = function (group, i, trigger) {
      list = groupOf(group);
      if (!list.length) return;
      opener = trigger || null;
      lb.classList.toggle('single', list.length < 2);
      show(i || 0);
      lb.classList.add('open');
      doc.classList.add('lb-open');
      if (lenis) lenis.stop();
      btnClose.focus({ preventScroll: true });
    };
    var close = function () {
      if (!lb.classList.contains('open')) return;
      lb.classList.remove('open');
      doc.classList.remove('lb-open');
      if (lenis) lenis.start();
      if (opener && opener.focus) opener.focus({ preventScroll: true });
    };
    zoomImgs.forEach(function (im) {
      if (!im.closest('a, button')) { im.setAttribute('tabindex', '0'); im.setAttribute('role', 'button'); }
      im.addEventListener('click', function (e) {
        e.preventDefault();
        var g = im.getAttribute('data-zoom');
        var l = groupOf(g);
        var s = im.currentSrc || im.src;
        var k = l.findIndex(function (x) { return (x.currentSrc || x.src) === s; });
        open(g, Math.max(0, k), im);
      });
      im.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); im.click(); } });
    });
    document.querySelectorAll('[data-zoom-open]').forEach(function (b) {
      b.addEventListener('click', function (e) { e.preventDefault(); open(b.getAttribute('data-zoom-open'), 0, b); });
    });
    btnClose.addEventListener('click', close);
    lb.querySelector('.lb-prev').addEventListener('click', function () { show(cur - 1); });
    lb.querySelector('.lb-next').addEventListener('click', function () { show(cur + 1); });
    document.addEventListener('keydown', function (e) {
      if (!lb.classList.contains('open')) return;
      if (e.key === 'Escape') close();
      else if (e.key === 'ArrowLeft' && list.length > 1) show(cur - 1);
      else if (e.key === 'ArrowRight' && list.length > 1) show(cur + 1);
      else if (e.key === 'Tab') {
        var f = Array.prototype.slice.call(lb.querySelectorAll('button')).filter(function (b) { return b.offsetParent && getComputedStyle(b).visibility !== 'hidden'; });
        var i = f.indexOf(document.activeElement);
        e.preventDefault();
        f[(i + (e.shiftKey ? -1 : 1) + f.length) % f.length].focus();
      }
    });
    // свайп: вліво/вправо — гортати, вниз — закрити; клік по фону — закрити
    var px = 0, py = 0, moved = false, down = false;
    stage.addEventListener('pointerdown', function (e) { if (e.target.closest('button')) return; down = true; moved = false; px = e.clientX; py = e.clientY; });
    stage.addEventListener('pointermove', function (e) { if (down && (Math.abs(e.clientX - px) > 10 || Math.abs(e.clientY - py) > 10)) moved = true; });
    stage.addEventListener('pointerup', function (e) {
      if (!down) return;
      down = false;
      var dx = e.clientX - px, dy = e.clientY - py;
      if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) && list.length > 1) show(cur + (dx < 0 ? 1 : -1));
      else if (dy > 90 && Math.abs(dy) > Math.abs(dx)) close();
    });
    stage.addEventListener('pointercancel', function () { down = false; });
    stage.addEventListener('click', function (e) { if (!moved && e.target === stage) close(); });
  })();

  /* ---------- кнопка «вгору» ---------- */
  var tt = document.createElement('button');
  tt.type = 'button';
  tt.className = 'totop';
  tt.setAttribute('aria-label', doc.lang === 'ru' ? 'Наверх' : 'Нагору');
  tt.innerHTML = '<svg class="tt-ring" viewBox="0 0 56 56" aria-hidden="true"><circle cx="28" cy="28" r="26" pathLength="100" stroke-dasharray="0 100"/></svg>' +
    '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 19V5"/><path d="m5 12 7-7 7 7"/></svg>';
  document.body.appendChild(tt);
  var ring = tt.querySelector('circle');
  tt.addEventListener('click', function () { scrollToY(0); });
  var ttUpdate = function () {
    var y = window.scrollY, max = document.documentElement.scrollHeight - window.innerHeight;
    tt.classList.toggle('show', y > 800);
    ring.setAttribute('stroke-dasharray', (max > 0 ? Math.min(100, y / max * 100) : 0).toFixed(1) + ' 100');
  };
  onScroll(ttUpdate);
  ttUpdate();
})();
"""
