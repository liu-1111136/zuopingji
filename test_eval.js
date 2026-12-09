(() => {
  const out = [];
  const exp = {bieshu:13, shihao:29, dianjing:17, zuidonghu:11, chashi:7};
  for (const [slug,n] of Object.entries(exp)) {
    document.querySelector('.g-item[data-project="'+slug+'"]').click();
    const got = document.querySelectorAll('#mBody .m-imgs img').length;
    const disp = getComputedStyle(document.querySelector('#modal')).display;
    out.push(slug+':'+got+'/'+n+':'+disp);
  }
  document.querySelector('.stack-card[data-project="baokemeng"]').click();
  out.push('stack-baokemeng:'+document.querySelectorAll('#mBody .m-imgs img').length);
  return out.join(' | ');
})()