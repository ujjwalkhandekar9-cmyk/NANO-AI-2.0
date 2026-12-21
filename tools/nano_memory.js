
const DB_NAME = "NANO_AI_EXACT_MEMORY";
const DB_VERSION = 1;

function openNanoMemory() {
  return new Promise((resolve, reject) => {
    const request = indexedDB.open(DB_NAME, DB_VERSION);

    request.onupgradeneeded = () => {
      const db = request.result;

      if (!db.objectStoreNames.contains("messages")) {
        const store = db.createObjectStore("messages", {
          keyPath: "id",
          autoIncrement: true
        });

        store.createIndex("timestamp", "timestamp");
        store.createIndex("role", "role");
      }
    };

    request.onsuccess = () => resolve(request.result);
    request.onerror = () => reject(request.error);
  });
}

async function saveExactMessage(role, content) {
  const db = await openNanoMemory();

  return new Promise((resolve, reject) => {
    const tx = db.transaction("messages", "readwrite");

    tx.objectStore("messages").add({
      role,
      content,
      timestamp: new Date().toISOString()
    });

    tx.oncomplete = () => {
      db.close();
      resolve(true);
    };

    tx.onerror = () => {
      db.close();
      reject(tx.error);
    };
  });
}

async function searchExactMemory(query) {
  const db = await openNanoMemory();

  return new Promise((resolve, reject) => {
    const tx = db.transaction("messages", "readonly");
    const request = tx.objectStore("messages").getAll();

    request.onsuccess = () => {
      const q = query.toLowerCase();

      resolve(
        request.result.filter(item =>
          item.content.toLowerCase().includes(q)
        )
      );

      db.close();
    };

    request.onerror = () => {
      db.close();
      reject(request.error);
    };
  });
}

async function getAllExactMemory() {
  const db = await openNanoMemory();

  return new Promise((resolve, reject) => {
    const tx = db.transaction("messages", "readonly");
    const request = tx.objectStore("messages").getAll();

    request.onsuccess = () => {
      resolve(request.result);
      db.close();
    };

    request.onerror = () => {
      db.close();
      reject(request.error);
    };
  });
}

async function deleteExactMemory() {
  const db = await openNanoMemory();

  return new Promise((resolve, reject) => {
    const tx = db.transaction("messages", "readwrite");
    tx.objectStore("messages").clear();

    tx.oncomplete = () => {
      db.close();
      resolve(true);
    };

    tx.onerror = () => {
      db.close();
      reject(tx.error);
    };
  });
}

