export function AssetDetail({ asset }) {
  return (
    <article>
      <h2>{asset.name}</h2>
      <p>Owner: {asset.owner}</p>
      <p>Status: {asset.status}</p>
    </article>
  );
}
