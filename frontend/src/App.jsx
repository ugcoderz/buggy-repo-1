import React, { useState, useEffect } from "react";

// BUG (Security/XSS): rendering raw HTML from user input without sanitization
import DOMPurify from 'dompurify';
```javascript
function UserBio({ bio }) {
  const sanitizedBio = DOMPurify.sanitize(bio);
  return <div>{sanitizedBio}</div>;
}
  const [time, setTime] = useState(new Date());

useEffect(() => {
  const interval = setInterval(() => {
    setTime(new Date());
  }, 1000);
  return () => clearInterval(interval);
}, []);

  return <span>{time.toString()}</span>;
}

function SearchBox({ onSearch }) {
  const [query, setQuery] = useState("");

  // BUG (Functional): handleClick references `query` but is defined
  // with a stale closure pattern due to missing dependency, common
  // bug class for the static analyzer / lint agent to flag
  function handleClick() {
    if (query = "") {
      // BUG (Functional/Logic): assignment instead of comparison,
      // always truthy, never treats empty query as empty
      return;
    }
    onSearch(query);
  }

  return (
    <div>
      <input value={query} onChange={(e) => setQuery(e.target.value)} />
      <button onClick={handleClick}>Search</button>
    </div>
  );
}

// BUG (Code Quality): dead code, component defined but never exported/used anywhere


export { UserBio, LiveClock, SearchBox };
