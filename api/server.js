import express from 'express';
import { readStore, appendReading } from './db.js';

const app = express();
const PORT = process.env.PORT || 3000;
app.use(express.json({ limit: '5mb' }));

app.get('/api/health', (req, res) => res.json({ ok: true }));
app.get('/api/readings', (req, res) => res.json(readStore()));
app.post('/api/readings', (req, res) => {
  const { deviceId, date, ...rest } = req.body || {};
  if (!deviceId) return res.status(400).json({ error: 'deviceId is required' });
  const entry = { deviceId, date: date || new Date().toISOString(), ...rest };
  appendReading(entry);
  res.status(201).json({ ok: true, entry });
});

app.listen(PORT, () => console.log('Smart Spirometry API on :' + PORT));
