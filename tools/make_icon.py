# The ball from the preview as an icon: python3 tools/make_icon.py > drunk.svg
N=16; r=[]
for j in range(N):
    for i in range(N):
        x=(i+.5)/N*2-1; y=(j+.5)/N*2-1; f=x*x+y*y
        if f<.62:
            z=(.62-f)**.5; l=max(0,(-.52*x-.62*y+.59*z)/.787); v=int(255*min(1,.1+.9*l))
            r.append(f'<rect x="{i*4+32}" y="{j*4+32}" width="4" height="4" fill="#{v:02x}{v:02x}{v:02x}"/>')
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="28 28 72 72" shape-rendering="crispEdges"><rect x="28" y="28" width="72" height="72" fill="#000"/>'+"".join(r)+"</svg>")
