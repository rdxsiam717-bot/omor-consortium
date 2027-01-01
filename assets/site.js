(function(){
"use strict";
document.documentElement.classList.add("js");
var KEY="omor-consortium-theme";
function current(){return document.documentElement.getAttribute("data-theme")||"dark";}
function paint(){
  var t=current();
  document.querySelectorAll("[data-theme-toggle]").forEach(function(b){
    b.setAttribute("aria-pressed",t==="light"?"true":"false");
    b.setAttribute("aria-label",t==="light"?"Switch to dark theme":"Switch to light theme");
    var meta=document.querySelector('meta[name="theme-color"]');
    if(meta){meta.setAttribute("content",t==="light"?"#f7f2e7":"#05080f");}
    var label=b.querySelector("[data-theme-label]");
    if(label){label.textContent=t==="light"?"Light":"Dark";}
  });
}
document.querySelectorAll("[data-theme-toggle]").forEach(function(b){
  b.addEventListener("click",function(){
    var next=current()==="light"?"dark":"light";
    document.documentElement.setAttribute("data-theme",next);
    try{localStorage.setItem(KEY,next);}catch(e){}
    paint();
  });
});
paint();
var navToggle=document.querySelector("[data-nav-toggle]");
var nav=document.getElementById("main-nav");
if(navToggle&&nav){
  navToggle.addEventListener("click",function(){
    var open=nav.classList.toggle("open");
    navToggle.setAttribute("aria-expanded",open?"true":"false");
  });
  nav.addEventListener("click",function(e){
    if(e.target.closest("a")){nav.classList.remove("open");
      navToggle.setAttribute("aria-expanded","false");}
  });
  document.addEventListener("keydown",function(e){
    if(e.key==="Escape"&&nav.classList.contains("open")){
      nav.classList.remove("open");
      navToggle.setAttribute("aria-expanded","false");navToggle.focus();}
  });
}
var reduced=window.matchMedia("(prefers-reduced-motion: reduce)").matches;
var items=document.querySelectorAll(".reveal");
if(reduced||!("IntersectionObserver" in window)){
  items.forEach(function(el){el.classList.add("in");});
}else{
  var io=new IntersectionObserver(function(entries){
    entries.forEach(function(en){
      if(en.isIntersecting){en.target.classList.add("in");io.unobserve(en.target);}
    });
  },{threshold:.12});
  items.forEach(function(el){io.observe(el);});
}
document.querySelectorAll("[data-year]").forEach(function(el){
  el.textContent=String(new Date().getFullYear());});
var search=document.querySelector("[data-route-search]");
if(search){
  search.addEventListener("input",function(){
    var q=search.value.toLowerCase();
    document.querySelectorAll("[data-route-item]").forEach(function(li){
      li.style.display=li.textContent.toLowerCase().indexOf(q)>-1?"":"none";
    });
  });
}
})();
