# fabrique.py : fabrique à poses. Une ligne = une pose. Usage : fabrique.py perso[,perso] geste[,geste] | fabrique.py tout
# Le dessin de base du personnage sert de modèle : pieds, taille et visage restent en place, seul le haut du corps joue.
import sys,json,glob,os
G={ # nom du geste : (ce que fait le corps, bouche)
'ecoute':'the head tilted a little to the side, both hands loosely joined in front of the belly, listening with interest, small closed smile',
'explique':'the near forearm raised in front of the chest with the open palm turned up while explaining, the other arm relaxed along the body, eyebrows up',
'ouvre':'both forearms opened wide to the sides at waist height, open palms up, shoulders raised, chest leaning forward, enthusiastic face',
'coeur':'the near hand laid flat on the heart, the head tilted and slightly lowered, the other arm relaxed, touched and tender face',
'pense':'the near hand holding the chin, the other arm folded across the belly, eyes looking up, thinking face',
'montre':'the far arm stretched out towards the right with an open hand showing something in the distance, the near hand on the hip, happy face',
'hanche':'both fists on the hips, chest forward, weight on one side, confident amused face',
'surpris':'both hands raised open near the shoulders, body leaning backwards, eyebrows very high, wide open eyes, surprised face',
'penche':'the whole upper body leaning forward towards the right, both hands open in front at waist height, attentive caring face',
'croise':'both arms folded across the chest, head tilted, calm amused face'}
P=json.load(open('/tmp/flux/persos.json'))
def travail(k,g):
    return {'p':f"Edit this painting. Keep exactly the same character ({P[k]['d']}), the same face, the same hair, the same clothes and colours, the same legs, the same feet in the same place, the same size, the same painting technique, brush strokes, outlines and light. Change only the pose of the arms, chest, shoulders and head: {G[g]}. Exactly two arms and two hands with five fingers each, the old arm position is gone. Both eyes and the mouth clearly visible, mouth closed. No jewellery added, no text, no pattern, plain flat mid grey background.",'ref':f"o/{P[k]['r']}_1.png",'w':832,'h':960}
if __name__=='__main__':
    K=sys.argv[1].split(',');E=sys.argv[2].split(',');q={}
    for g in E:
        for k in K:
            n=f'{k}_{g}'
            if not os.path.exists(f'o/{n}_1.png'):q[n]=travail(k,g)
    i=len(glob.glob('faits_f*'))+len(glob.glob('q/*'));json.dump(q,open(f'q/f{i:03d}.json','w'),indent=1);print(len(q),'poses en file')
