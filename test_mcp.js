const EventSource = require('eventsource');

async function testMcp() {
  const url = 'https://21st.dev/api/mcp';
  const apiKey = '21st_sk_7365f573b800ead362e775fde7cddf0fa3953b9ee83bfb55e0d88453cc2ccaa9';

  console.log('Connecting to SSE endpoint...');
  const es = new EventSource(url, {
    headers: {
      'x-api-key': apiKey
    }
  });

  es.onmessage = async (e) => {
    const data = JSON.parse(e.data);
    if (data.endpoint) {
      console.log('Received POST endpoint:', data.endpoint);
      const postUrl = new URL(data.endpoint, url).toString();
      
      console.log('Sending tools/list request...');
      const response = await fetch(postUrl, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'x-api-key': apiKey
        },
        body: JSON.stringify({
          jsonrpc: '2.0',
          id: 1,
          method: 'tools/list',
          params: {}
        })
      });

      console.log('Response status:', response.status);
      // The response to tools/list might come via SSE or HTTP response depending on transport
      // Usually POST returns 202 Accepted and the actual response comes over SSE
    } else {
      console.log('Received SSE message:', data);
      if (data.id === 1) {
        console.log('Tools listed successfully!');
        if (data.result && data.result.tools) {
            data.result.tools.forEach(t => console.log('Tool:', t.name));
        }
        process.exit(0);
      }
    }
  };

  es.onerror = (err) => {
    console.error('SSE Error:', err);
  };
}

testMcp();
