import React from 'react';
import {staticFile} from 'remotion';
import {SceneLayout} from '../components/SceneLayout';
export const Scene4Controles: React.FC = () => <SceneLayout image={staticFile('img/scenes/scene-04-controles.png')} eyebrow="ESCENA 04 · PLAN DE ACCIÓN" title={'Asegurar antes\nde continuar'} description="Aplicar la jerarquía de controles: eliminar, proteger físicamente, establecer procedimientos y usar EPP como complemento." badge="Técnico · Supervisor · Mantenimiento · SST" accent="#FFB45D" />;
