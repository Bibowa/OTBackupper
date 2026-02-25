import { get } from './api.js';

document.addEventListener('DOMContentLoaded', () => {
    document.getElementById('btn-disk').addEventListener('click', async () => {
        const result = document.getElementById('result');
        
        try {
            const data = await get('/disk');
            const toGB = (bytes) => (bytes / 1e9).toFixed(2);

            result.innerHTML = `
                <p>Totale: ${toGB(data.total)} GB</p>
                <p>Usato: ${toGB(data.used)} GB</p>
                <p>Libero: ${toGB(data.free)} GB</p>
            `;
        } catch (err) {
            result.innerText = 'Errore: ' + err.message;
        }
    });
});
