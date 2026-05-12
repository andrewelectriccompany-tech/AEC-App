export function AssetList({ assets }) {
  return (
    <section>
      <h1>Assets</h1>
      <ul>{assets.map((a) => <li key={a.id}>{a.name}</li>)}</ul>
    </section>
  );
}
