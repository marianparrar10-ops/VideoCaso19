import React from 'react';
import {staticFile} from 'remotion';
import {SceneLayout} from '../components/SceneLayout';
export const Scene2Hechos: React.FC = () => <SceneLayout image={staticFile('img/scenes/scene-02-hechos.png')} eyebrow="ESCENA 02 · RELATO DE LOS HECHOS" title={'La zona quedó\nsin protección'} description="Una baldosa quedó parcialmente levantada, sin conos ni barreras. Otro ingeniero pisó el borde inestable y cayó." badge="La abertura no estaba aislada ni señalizada" accent="#FFB45D" />;
