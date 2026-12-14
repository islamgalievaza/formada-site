// 14.12.2026: станции метро Ташкента (OSM) и залы в радиусе 1 км — для /zallar/metro/
import metroRaw from './metro.json';
import { tashkentGyms, distM, type Gym } from './index';
export type Station = { slug: string; ru: string; uz: string; line: string; lat: number; lon: number };
export const stations = metroRaw as Station[];
export const METRO_R = 1000;
export const nearStation = (st: Station): Gym[] => tashkentGyms.filter((g) => g.geo && distM(g.geo, st) <= METRO_R).sort((a, b) => distM(a.geo!, st) - distM(b.geo!, st));
