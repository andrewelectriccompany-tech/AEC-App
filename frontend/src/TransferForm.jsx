import { useState } from 'react';

export function TransferForm({ onTransfer }) {
  const [toOwner, setToOwner] = useState('');
  return (
    <form onSubmit={(e) => { e.preventDefault(); onTransfer(toOwner); setToOwner(''); }}>
      <label htmlFor="to-owner">Transfer To</label>
      <input id="to-owner" value={toOwner} onChange={(e) => setToOwner(e.target.value)} />
      <button type="submit">Transfer</button>
    </form>
  );
}
