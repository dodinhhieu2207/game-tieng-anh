(() => {
  const labels = {
    frame: 'Try the blue words again.',
    animal: 'Listen and try the animal name again.',
    unvoiced: 'I heard /s/. Feel your throat buzz for /z/.',
    buzz: 'Try the last sound again. Buzz /z/ at the end.',
    one: 'Just one. Stop before the /z/ sound.',
    unclear: 'I couldn’t hear clearly. Try again closer to the mic.',
    pass: 'Great speaking!',
    unavailable: 'Speech check unavailable. Retry or practise with your teacher.'
  };

  class ZooCoach {
    constructor(game) {
      this.game = game;
      this.strict = true;
      this.stamps = new Set();
      this.lifetime = new AbortController();
      if (!navigator.connection?.saveData && navigator.mediaDevices?.getUserMedia && window.MediaRecorder) {
        this.prepare();
      }
    }
    prepare() {
      if (!this.loading) {
        this.loading = this.request({},this.lifetime.signal)
          .catch(()=>'unavailable')
          .then(result=>{
            if (result !== 'ready') this.loading = null;
            return result;
          });
      }
      return this.loading;
    }
    panel() {
      const {index,item,count} = this.game;
      const passed = this.stamps.has(index);
      const many = count > 1;
      const pair = group => {
        const key = (group?'many':'one')+'/'+item;
        const words = group ? ['They’re',item+'<b>s</b>.'] : ['It’s','a',item+'.'];
        return words.map(word=>`<span data-spoken="${key}">${word}</span>`).join(' ');
      };
      return `<section class="zoo-coach" aria-label="Speaking practice">
        <details class="zoo-compare-voices"><summary>Hear both</summary><div class="zoo-pair">${[false,true].map(group =>
          `<button data-action="compare-${group?'many':'one'}" aria-label="Hear ${item}${group?'s':''}">
            ${pair(group)}</button>`).join('')}</div></details>
        <div class="zoo-check">
          <button type="button" class="zoo-record" data-action="record"><img src="assets/unit6/lesson2/08_Pronunciation/ranger-mic.svg" alt=""><span>Speak</span></button>
          <div>
          <div role="status">${passed?labels.pass:many?'Buzz at the end!':'Say the whole sentence.'}</div></div>
          <img class="zoo-stamp" alt="Stamp earned" src="assets/unit6/lesson2/08_Pronunciation/paw-stamp.svg" ${passed?'':'hidden'}>
        </div>
        <details class="zoo-teacher"><summary>Teacher</summary><button class="zoo-switch" data-action="switch-coach">${this.strict?'Teacher practice without mic':'Use AI speaking check'}</button></details>
      </section>`;
    }
    cancel() {
      if (this.attempt && !this.finished) {
        const status = this.game.root.querySelector('.zoo-check [role=status]');
        if (status) status.textContent = 'Tap Speak to try again.';
      }
      this.attempt?.abort();
      this.attempt = null;
      this.stream?.getTracks().forEach(track=>track.stop());
      this.stream = null;
      clearTimeout(this.timer);
      this.recorder = null;
      const button = this.game.root.querySelector('.zoo-record');
      if (button) {
        button.disabled = false;
        button.querySelector('span').textContent = 'Speak';
        button.classList.remove('live');
      }
    }
    dispose() {
      this.cancel();
      this.lifetime.abort();
      this.worker?.terminate();
    }
    async request(data,signal) {
      if (!this.worker) this.worker = new Worker('shared/zoo-phones.js?v=1');
      const worker = this.worker;
      return new Promise(resolve=>{
        const fail = () => {
          worker.terminate();
          this.worker = null;
          this.loading = null;
          finish('unavailable');
        };
        const timeout = setTimeout(fail, data.samples ? 30000 : 150000);
        function finish(result) {
          clearTimeout(timeout);
          signal.removeEventListener('abort',fail);
          resolve(result);
        }
        signal.addEventListener('abort',fail,{once:true});
        worker.onerror = fail;
        worker.onmessage = e => finish(e.data);
        worker.postMessage(data);
      });
    }
    async speak(button) {
      if (this.recorder) { button.disabled = true; this.recorder.stop(); return; }
      const game = this.game;
      game.stop();
      this.finished = false;
      this.attempt = new AbortController();
      const {signal} = this.attempt;
      const panel = button.closest('.zoo-check');
      const status = panel.querySelector('[role=status]');
      const label = button.querySelector('span');
      button.disabled = true;
      status.textContent = 'Allow microphone access to speak.';
      const ready = this.prepare();
      try {
        const stream = await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:true}});
        if (signal.aborted) { stream.getTracks().forEach(t=>t.stop()); return; }
        this.stream = stream;
        const recorder = this.recorder = new MediaRecorder(stream);
        const chunks = [];
        const complete = new Promise((resolve,reject)=>{
          recorder.ondataavailable = e=>chunks.push(e.data);
          recorder.onstop = resolve;
          recorder.onerror = reject;
        });
        recorder.start();
        status.textContent = 'Listening… Tap Stop when you finish.';
        label.textContent = 'Stop';
        button.classList.add('live');
        button.disabled = false;
        this.timer = setTimeout(()=>{if (recorder.state==='recording') recorder.stop();},5000);
        await complete;
        if (signal.aborted) return;
        clearTimeout(this.timer);
        stream.getTracks().forEach(t=>t.stop());
        this.recorder = null;
        button.disabled = true;
        button.classList.remove('live');
        label.textContent = 'Checking';
        status.textContent = 'Checking your voice…';
        const decoder = new OfflineAudioContext(1,1,16000);
        const buffer = await decoder.decodeAudioData(await new Blob(chunks).arrayBuffer());
        if (signal.aborted) return;
        if (await ready !== 'ready') throw Error('Voice check unavailable');
        if (signal.aborted) return;
        status.textContent = 'Listening for the ending…';
        const result = await this.request({samples:buffer.getChannelData(0),animal:game.item,many:game.count>1},signal);
        if (signal.aborted) return;
        status.textContent = labels[result];
        if (result==='pass') {
          this.stamps.add(game.index);
          panel.querySelector('.zoo-stamp').hidden = false;
          game.body.querySelector('[data-action=next]').disabled = false;
          game.feedback('correct',button);
        } else if (!['unclear','unavailable'].includes(result)) game.feedback('retry',button);
      } catch {
        if (!signal.aborted) status.textContent = labels.unavailable;
      } finally {
        if (!signal.aborted) { this.finished = true; this.cancel(); }
      }
    }
  }
  window.ZooCoach = ZooCoach;
})();
