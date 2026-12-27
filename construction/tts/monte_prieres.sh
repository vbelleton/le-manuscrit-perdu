# montage des prières en langues : coupe sur une phrase, silences ôtés, débit accéléré, aucun fond ajouté
S=${1:-/tmp}; D=/tmp/w/tts/prieres; mkdir -p $D
v(){ awk "BEGIN{print $1}"; }
m(){ # nom début fin vitesse hauteur (rapproche les voix : garçon vers 220 Hz, fille vers 250)
 ffmpeg -v error -y -ss $2 -to $3 -i $S/col_$1_4.wav -af "silenceremove=start_periods=1:start_threshold=-38dB:stop_periods=-1:stop_duration=0.14:stop_threshold=-34dB,asetrate=$(v 24000*$5),aresample=32000,atempo=$(v $4/$5),highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=2,loudnorm=I=-15:TP=-1.5:LRA=7,afade=t=in:d=0.02,areverse,afade=t=in:d=0.08,areverse" -ar 32000 -ac 1 -b:a 64k $D/$1.mp3; }
m hebreu1_g 0.9 6.62 1.2 1; m hebreu1_f 0 5.22 1.2 0.88
m hebreu2_g 0 9.05 1.22 0.8; m hebreu2_f 0 8.7 1.22 1
m grec1_g 0 8 1.2 1.05; m grec1_f 0 7.5 1.2 0.85
m latin1_g 0 4.25 1.1 1.28; m latin1_f 0 5.3 1.15 0.9
m arameen1_g 0.8 7.2 1.2 0.85; m arameen1_f 0 9.5 1.2 1
m long_g 0 17.1 1.22 0.88; m long_f 0 16.5 1.22 1.04
