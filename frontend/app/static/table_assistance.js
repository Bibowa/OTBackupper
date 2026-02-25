
//Recupero dati da Monday
async function fetchBoardData() {

    const response = await fetch('/get-assistance-data');  // Request to our Flask server
    const data = await response.json();  // Parse the JSON response
    console.log('Recupero dati');
    console.log(data);

    // Check if data is received
    if (data.errors) {
        console.error('Error fetching data:', data.errors);
        return;
    }

    // Display the board data
    const boardData = data.data.boards[0].items_page.items;  // Extract data from the response
    createTable('table-container', boardData, {tableClass: 'custom-table', onAction: onComplete});

};

async function fetchPopupData(){

    const response = await fetch('/get-popup-data');
    const data = await response.json();
    console.log('Recupero Dati Popup');
    console.log(data);

    if (data.errors){
        console.error('Error fetching data:', data.errors);
        return;
    }
};



const data = [
    {id:1, title: 'Backup server', owner: 'Luca', status: 'In corso', due: '2025-08-20'},
    {id:2, title: 'Aggiornamento dipendenze', owner: 'Anna', status: 'Pianificato', due: '2025-09-02'},
    {id:3, title: 'Pulizia logs', owner: 'Marco', status: 'Completato', due: '2025-07-31'},
    {id:4, title: 'Controllo sicurezza', owner: 'Giulia', status: 'In corso', due: '2025-08-25'},
];



/**
 * Crea e inserisce la tabella nel DOM
 * @param {string} containerId
 * @param {Array<Object>} rows
 * @param {Array<Object>} cols
 * @param {{tableClass:string, onAction:Function}} options
 */
function createTable(containerId, boardData, options = {}){
    const container = document.getElementById(containerId);
    container.innerHTML = null; // reset

    const table = document.createElement('table');
    table.className = options.tableClass || 'custom-table';

    // thead
    const thead = document.createElement('thead');
    const trHead = document.createElement('tr');

    const headerColumns = ['ID', 'Name', 'Commessa', 'Data', 'Dettagli', 'Stampa'];

    headerColumns.forEach(header => {
        const th = document.createElement('th');
        th.textContent = header;
        trHead.appendChild(th);
    });
    // colonna azione
    //const thAction = document.createElement('th');
    //thAction.textContent = 'Azioni';
    //trHead.appendChild(thAction);
    thead.appendChild(trHead);
    table.appendChild(thead);

    // tbody
    //const tbody = document.createElement('tbody');

    boardData.forEach(item => {
        const row = document.createElement('tr');

        const tdId = document.createElement('td');
        tdId.textContent = item.id;
        row.appendChild(tdId);

        const tdName = document.createElement('td');
        tdName.textContent = item.name;
        row.appendChild(tdName);

        //Numero Commessa Intervento
        const tdColumns = document.createElement('td');
        tdColumns.textContent = item.column_values[0].text;
        row.appendChild(tdColumns);
    
        //Data Intervento
        const tdColumnDate = document.createElement('td');
        tdColumnDate.textContent = item.column_values[1].text;
        row.appendChild(tdColumnDate);
        
        //Informazioni aggiuntive
        const tdDetails = document.createElement('td');
        const btn_details = document.createElement('button');
        btn_details.className = 'btn';
        btn_details.textContent = 'Apri';
        btn_details.addEventListener('click', function() {
            openPopupDetails()
        })

        tdDetails.appendChild(btn_details);
        row.appendChild(tdDetails);

        //Stampa
        const tdButton = document.createElement('td');
        const btn = document.createElement('button');
        
        btn.className = 'btn';
        btn.textContent = 'Stampa';
        
        btn.addEventListener('click', function() {
            alert("Stampa!");
        })

        tdButton.appendChild(btn);
        row.appendChild(tdButton);
        table.appendChild(row);
    })


    /*
    rows.forEach(row => {
    const tr = document.createElement('tr');
    cols.forEach(c => {
        const td = document.createElement('td');

        // se vogliamo formattare lo status con una chip
        if(c.key === 'status'){
        const span = document.createElement('span');
        span.className = 'chip';
        span.textContent = row[c.key];
        td.appendChild(span);
        } else {
        td.textContent = row[c.key] ?? '';
        }

        tr.appendChild(td);
    });

    // cella azione
    const tdAct = document.createElement('td');
    const btn = document.createElement('button');
    btn.className = 'btn';
    btn.textContent = 'Completa';
    btn.addEventListener('click', () => {
        if(typeof options.onAction === 'function') options.onAction(row);
    });
    tdAct.appendChild(btn);
    tr.appendChild(tdAct);

    tbody.appendChild(tr);
    });
    */

    
    container.appendChild(table);

    // Aggiorna contatore
    const count = document.getElementById('count');
    if(count) count.textContent = boardData.length + (boardData.length === 1 ? ' elemento' : ' elementi');

    const loadingState = document.getElementById('loading-state');
    if (loadingState) loadingState.style.display = 'none';
}

// Esempio di callback per il pulsante 'Completa'
function onComplete(row){
    // qui potresti inviare una fetch al server, aggiornare lo stato nello stato locale, ecc.
    alert('Hai completato: ' + row.title);
}

// Inizializzazione
//createTable('table-container', data, columns, {tableClass: 'custom-table', onAction: onComplete});

// Se vuoi aggiornare i dati dinamicamente più avanti, richiama createTable con i nuovi dati
// Es: setTimeout(() => { data.push({id:5, title:'Nuova', owner:'Paolo', status:'Pianificato', due:'2025-10-01'}); createTable('table-container', data, columns, {onAction:onComplete}) }, 3000)

function openPopupDetails(){
    document.getElementById("popup-overlay").classList.remove("hidden");
    fetchPopupData();
}


document.getElementById("close-popup").addEventListener("click", () => {
  document.getElementById("popup-overlay").classList.add("hidden");
});

document.getElementById("popup-overlay").addEventListener("click", e => {
  if (e.target.id === "popup-overlay") {
    document.getElementById("popup-overlay").classList.add("hidden");
  }
});

//Start Script
window.onload = fetchBoardData;