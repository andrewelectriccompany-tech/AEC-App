import { useEffect, useMemo, useState } from 'react';

import { api } from './api';
import { AssetDetail } from './AssetDetail';
import { AssetList } from './AssetList';
import { TransferForm } from './TransferForm';

const DEV_TOKEN = import.meta.env.VITE_API_TOKEN ?? 'replace-with-real-token';

export function App({ token = DEV_TOKEN }) {
  const [assets, setAssets] = useState([]);
  const [selectedId, setSelectedId] = useState(null);
  const [selectedAsset, setSelectedAsset] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [offset, setOffset] = useState(0);
  const limit = 10;

  const selected = useMemo(() => assets.find((a) => a.id === selectedId), [assets, selectedId]);

  useEffect(() => {
    let active = true;
    setLoading(true);
    api
      .listAssets(token, { limit, offset })
      .then((data) => {
        if (!active) return;
        setAssets(data);
        setSelectedId(data[0]?.id ?? null);
      })
      .catch((err) => setError(err.message))
      .finally(() => setLoading(false));
    return () => {
      active = false;
    };
  }, [token, offset]);

  useEffect(() => {
    if (!selectedId) {
      setSelectedAsset(null);
      return;
    }
    api.getAsset(selectedId, token).then(setSelectedAsset).catch((err) => setError(err.message));
  }, [selectedId, token]);

  async function onTransfer(nextOwner) {
    if (!selectedId || !nextOwner.trim()) return;
    try {
      const updated = await api.transferAsset(selectedId, nextOwner, token);
      setSelectedAsset(updated);
      setAssets((prev) => prev.map((a) => (a.id === updated.id ? updated : a)));
    } catch (err) {
      setError(err.message);
    }
  }

  if (loading) return <p>Loading assets…</p>;
  if (error) return <p role="alert">{error}</p>;
  if (!assets.length) return <p>No assets found.</p>;

  return (
    <main>
      <AssetList assets={assets} />
      <div>
        <button type="button" disabled={offset === 0} onClick={() => setOffset((n) => Math.max(0, n - limit))}>Prev</button>
        <button type="button" disabled={assets.length < limit} onClick={() => setOffset((n) => n + limit)}>Next</button>
      </div>
      <select aria-label="Asset selector" value={selectedId ?? ''} onChange={(e) => setSelectedId(e.target.value)}>
        {assets.map((asset) => (
          <option key={asset.id} value={asset.id}>
            {asset.name}
          </option>
        ))}
      </select>
      {selectedAsset || selected ? <AssetDetail asset={selectedAsset || selected} /> : null}
      <TransferForm onTransfer={onTransfer} />
    </main>
  );
}
