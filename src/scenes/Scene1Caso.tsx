import React from 'react';
import {staticFile} from 'remotion';
import {SceneLayout} from '../components/SceneLayout';
export const Scene1Caso: React.FC = () => <SceneLayout image={staticFile('img/scenes/scene-01-caso.png')} eyebrow="CASO 19 · SST EN ENTORNOS TI" title={'Una baldosa abierta,\nun riesgo crítico'} description="Caída en piso técnico de un centro de datos" badge="Hueco de 40 cm · Esguince grave de rodilla" />;
