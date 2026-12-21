import sys
path=sys.argv[1]; s=open(path,encoding='utf-8').read()
def rep(a,b,n=1):
    global s; assert s.count(a)==n,(a[:70],s.count(a)); s=s.replace(a,b)
if 'HALO PHOTO (2026-12)' in s: print('déjà'); sys.exit()
rep("    flush(N);\n    const vg=og.createRadialGradient",r"""    /* HALO PHOTO (2026-12) : halo lumineux autour des zones très claires (LED, reflets), comme un vrai objectif */
    {const q=4,bw=Math.ceil(w/q),bh=Math.ceil(h/q),B=new Float32Array(bw*bh*3),T=new Float32Array(bw*bh*3),inv=1/N,thr=S.night?.5:.82,k2=1/(q*q);
     for(let y=0;y<h;y++){const by=(y/q|0)*bw;for(let x=0;x<w;x++){const i=(y*w+x)*3,r=acc[i]*inv,g2=acc[i+1]*inv,b=acc[i+2]*inv,l=.2126*r+.7152*g2+.0722*b;if(l>thr){const f=(l-thr)/l*k2,bi=(by+(x/q|0))*3;B[bi]+=r*f;B[bi+1]+=g2*f;B[bi+2]+=b*f}}}
     const blur=(src,dst,rad,horiz)=>{const n=horiz?bw:bh,m=horiz?bh:bw,d=2*rad+1;for(let a=0;a<m;a++){for(let ch=0;ch<3;ch++){let sum=0;const idx=t=>((horiz?a*bw+t:t*bw+a)*3+ch);for(let t=-rad;t<=rad;t++)sum+=src[idx(Math.min(n-1,Math.max(0,t)))];for(let t=0;t<n;t++){dst[idx(t)]=sum/d;sum+=src[idx(Math.min(n-1,t+rad+1))]-src[idx(Math.max(0,t-rad))]}}}};
     const rad=Math.max(2,Math.round(bw/90));for(let p=0;p<3;p++){blur(B,T,rad,true);blur(T,B,rad,false)}
     const st=(S.night?.55:.22)*N;for(let y=0;y<h;y++){const by=(y/q|0)*bw;for(let x=0;x<w;x++){const i=(y*w+x)*3,bi=(by+(x/q|0))*3;acc[i]+=B[bi]*st;acc[i+1]+=B[bi+1]*st;acc[i+2]+=B[bi+2]*st}}}
    flush(N);
    {const id=og.getImageData(0,0,w,h),d=id.data;for(let j=0;j<d.length;j+=4){const n=(Math.random()+Math.random()-1)*3.2;d[j]+=n;d[j+1]+=n;d[j+2]+=n}og.putImageData(id,0,0)}
    const vg=og.createRadialGradient""")
open(path,'w',encoding='utf-8').write(s);print('ok fixes16')
