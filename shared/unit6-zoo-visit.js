(() => {
  'use strict';
  const base = 'assets/unit6/lesson2/';
  const animals = ['tiger', 'bear', 'bird', 'hippo', 'crocodile'];
  const counts = {tiger: 1, bear: 2, bird: 3, hippo: 2, crocodile: 2};
  // Final Z peaks from the five approved plural recordings (seconds).
  const buzzPeaks = {tiger:.94,bear:1.08,bird:.76,hippo:.88,crocodile:.94};
  const areas = [[17,30],[49,30],[82,29],[25,69],[75,69]];
  const pages = [['arrive',null],['tiger','tiger'],['hippos','hippo'],['birds','bird'],['bears','bear'],['crocodiles','crocodile'],['home',null]];
  const modes = {picture:['u6zoopicture','Picture Talk'],story:['u6zoostory','Tom’s Day at the Zoo'],build:['u6zoobuild','Let’s Build a Zoo'],buzz:['u6zoobuzz','One, Many & Buzz']};
  const menu = '#/unit/6/lesson/2?mode=practice';
  const action = (label, name, primary = false) => `<button type="button" data-action="${name}" class="${primary ? 'zoo-primary' : ''}">${label}</button>`;
  const img = (file, alt = '', extra = '') => `<img src="${base}${file}" alt="${alt}" draggable="false" ${extra}>`;
  const card = (animal, count) => img(`04_Singular_Plural_Flashcards/${animal}-${count === 1 ? 'one' : 'many'}-picture.png`, `${count === 1 ? 1 : Math.max(2, counts[animal])} ${animal}${count > 1 ? 's' : ''}`);
  const question = count => count === 1 ? 'What’s this?' : 'What are they?';
  const numberKey = count => count === 1 ? 'one' : 'many';
  const plural = animal => `${animal}s`;
  let active;
  for (const animal of animals) {
    const preload = new Image();
    preload.src = `${base}03_Animal_PNGs/${animal}.png`;
  }

  class ZooVisit {
    constructor(mode) {
      this.mode = mode;
      this.index = 0;
      this.placed = [];
      if (mode === 'buzz') this.coach = new ZooCoach(this);
      this.revealed = false;
      this.chosenFrame = false;
      this.revealAnimal = false;
      this.motion = matchMedia('(prefers-reduced-motion: reduce)');
      this.abort = new AbortController();
      setStage(`<section class="zoo-visit zoo-${mode}" aria-label="${modes[mode][1]}"><div class="zoo-content"></div><p class="zoo-status" role="status"></p></section>`);
      this.root = document.querySelector('.zoo-visit');
      this.body = this.root.querySelector('.zoo-content');
      this.root.addEventListener('click', event => this.click(event.target.closest('button')));
      document.addEventListener('visibilitychange', () => { if (document.hidden) this.stop(); }, {signal:this.abort.signal});
      document.addEventListener('toybuddy:enter', () => this.stop(), {signal:this.abort.signal});
      restartCurrent = () => start(mode);
      replayCurrent = () => this.listen();
      this.show();
    }
    get item() {
      if (this.mode === 'story') return pages[this.index][1];
      if (this.mode === 'buzz') return animals[Math.floor(this.index / 2)];
      if (this.mode === 'picture') return this.selection;
      return animals[this.index];
    }
    get count() { return this.mode === 'buzz' ? (this.index % 2 === 0 ? 1 : Math.max(2, counts[this.item])) : counts[this.item]; }
    get ready() { return this.mode !== 'build' || this.placed.includes(this.item); }
    status(text = '') { this.root.querySelector('.zoo-status').textContent = text; }
    stop() {
      this.coach?.cancel();
      if (this.audio) { this.audio.pause(); this.audio = null; }
      this.root.querySelector('.zoo-bee-motion')?.remove();
      this.root.classList.remove('zoo-buzzing');
      if (this.highlight) cancelAnimationFrame(this.highlight);
      this.root.querySelectorAll('.zoo-last-sound').forEach(el=>el.classList.remove('zoo-last-sound'));
      this.root.querySelectorAll('.zoo-lit').forEach(el => el.classList.remove('zoo-lit'));
    }
    play(key, onPlaying) {
      this.stop();
      if (window.LearningApp?.isMuted?.() || document.querySelector('#soundFx')?.checked === false) return;
      const clip = window.Unit6ZooClips?.clips[key];
      if (!clip || (clip.kind !== 'phoneme-excerpt' && (!clip.transcriptMatch || !clip.alignmentValid))) { this.status('Audio unavailable. Say it with your teacher.'); return; }
      const player = this.audio = new Audio(clip.src);
      const words = [...this.root.querySelectorAll('[data-spoken]')].filter(el=>el.dataset.spoken===key);
      const peak = key.startsWith('many/') ? buzzPeaks[this.item] : null;
      const tick = () => {
        if (this.audio !== player || player.ended) { this.stop(); return; }
        words.forEach((el, i) => {
          const t = clip.words[i % clip.words.length];
          const suffix = peak && el.querySelector('b');
          const end = suffix ? Math.max(t?.end || 0,peak+.14) : t?.end;
          el.classList.toggle('zoo-lit', !!t && player.currentTime >= t.start && player.currentTime < end);
          if (suffix) suffix.classList.toggle('zoo-last-sound',player.currentTime >= peak-.07 && player.currentTime < peak+.17);
        });
        this.highlight = requestAnimationFrame(tick);
      };
      this.status();
      player.addEventListener('ended', () => { if (this.audio === player) this.stop(); }, {once:true});
      player.play().then(() => { if (this.audio === player) { onPlaying?.(); tick(); } }).catch(() => {
        if (this.audio !== player) return;
        this.stop(); this.status('Could not play. Tap to try again.');
      });
    }
    listen() { if (this.item && this.ready && (this.mode !== 'buzz' || this.revealAnimal)) this.play('questions/' + numberKey(this.count)); }
    map() {
      const picture = this.mode === 'picture';
      const hotspots = animals.map((animal, i) => {
        const [x,y] = areas[i];
        const label = picture ? `Look at ${plural(animal)}` : `Place animals in area ${i+1}`;
        return `<button class="zoo-area" data-area="${animal}" aria-label="${label}" aria-pressed="${picture ? animal === this.selection : this.placed.includes(animal)}" style="--x:${x}%;--y:${y}%">${picture ? '<span>＋</span>' : this.placed.includes(animal) ? '✓' : i+1}</button>`;
      }).join('');
      const occupants = this.placed.map(animal => {
        const [x,y] = areas[animals.indexOf(animal)];
        return `<div class="zoo-occupants" style="--x:${x}%;--y:${y}%">${Array.from({length:counts[animal]}, () => img(`03_Animal_PNGs/${animal}.png`)).join('')}</div>`;
      }).join('');
      return `<div class="zoo-map">${img(picture ? '01_Big_Pictures/picture-talk.webp' : '02_Zoo_Backgrounds/empty-zoo.webp', picture ? 'Zoo with five animal areas' : 'Empty zoo with five animal areas')}${occupants}${hotspots}</div>`;
    }
    speech(buzz = '') {
      if (!this.item || !this.ready) return '';
      const part = numberKey(this.count);
      const choose = this.mode === 'buzz' && !this.chosenFrame && !this.revealed;
      const choices = choose ? `<div class="zoo-choice">${action('It’s a …','frame-one')}${action('They’re …','frame-many')}</div>` : '';
      const model = choose ? '' : action(this.revealed ? 'Hear the model' : 'Show & hear the model','model',true);
      const key = `${part}/${this.item}`;
      const parts = (this.count === 1 ? `It’s a ${this.item}.` : `They’re ${plural(this.item)}.`).split(' ');
      const printed = parts.map(word => `<span data-spoken="${key}">${part==='many' && word.endsWith('s.') ? word.slice(0,-2)+'<b class="zoo-suffix">s</b>.' : word}</span>`).join(' ');
      if (this.mode === 'buzz') {
        const prompt = this.revealed ? `<p class="zoo-model">${printed}</p>` : '';
        return `<div class="zoo-speech">
          <button class="zoo-question" data-action="ask"><span aria-hidden="true">▶</span> ${question(this.count)}</button>
          ${prompt}${choices}
          ${choose ? '' : `<div class="zoo-listen-row">${action(this.revealed ? '▶ Listen' : '▶ Hear the answer','model',true)}${buzz}</div>`}
        </div>`;
      }
      return `<div class="zoo-speech"><div><h3>${question(this.count)}</h3>${this.revealed ? `<p class="zoo-model">${printed}</p>` : '<p>Look, count, and say the whole answer.</p>'}</div><div class="zoo-actions">${action('Hear the question','ask')}${model}</div>${choices}</div>`;
    }
    mission() {
      const area = this.index + 1;
      const group = Array.from({length:this.count},()=>img(`03_Animal_PNGs/${this.item}.png`)).join('');
      const name = this.count === 1 ? this.item : plural(this.item);
      return `<button class="zoo-ticket" data-action="ticket" aria-haspopup="dialog">
        Area ${area} · ${this.count} ${name} <span>View ticket</span></button>
        <dialog class="zoo-board" aria-labelledby="zoo-mission-title">
          <div class="zoo-board-inner">
            <strong>Area ${area}</strong>
            <div class="zoo-board-group">${group}</div>
            <h2 id="zoo-mission-title">${this.count} ${this.item}${this.count>1?'<b>s</b>':''}</h2>
            ${action('Let’s go!','start-mission',true)}
          </div>
        </dialog>`;
    }
    show() {
      let scene = '';
      if (this.mode === 'picture') scene = `<h2>What can you see?</h2>${this.map()}${this.item ? `<div class="zoo-closeup">${card(this.item,this.count)}</div>${this.speech()}` : '<p>Point to an animal area to explore.</p>'}`;
      if (this.mode === 'story') {
        const [page] = pages[this.index];
        scene = `<h2>${['At the zoo gate','Look at the tiger','By the pond','Look up!','In the shade','Beside the water','Time to go home'][this.index]}</h2><div class="zoo-page">${this.missing ? `<div class="zoo-missing" role="img" aria-label="Missing picture">?</div>` : img(`06_Storytelling/${page}.webp`)}</div>${this.missing ? this.puzzle() : this.speech()}${this.index===6 ? `<p class="zoo-model"><span data-spoken="story/happy">Tom</span> <span data-spoken="story/happy">is</span> <span data-spoken="story/happy">happy.</span></p>${action('Hear the ending','happy')}` : ''}<div class="zoo-actions">${this.index ? action('Back','prev') : ''}${this.item && !this.missing ? action('Find the missing picture','missing') : ''}${!this.missing && this.index<pages.length-1 ? action('Turn the page','next',true) : ''}${this.index===6 ? action('Back to activities','menu',true) : ''}</div>`;
      }
      if (this.mode === 'build') {
        const completed = this.index === animals.length;
        const options = completed || this.ready ? '' : `<div class="zoo-options">${[1,2,3].map(n => `<button data-quantity="${n}" aria-pressed="${this.quantity === n}">${Array.from({length:n}, () => img(`03_Animal_PNGs/${this.item}.png`)).join('')}<span>${n}</span></button>`).join('')}</div>`;
        scene = `<h2>${completed?'Your zoo is ready!':'Let’s build a zoo'}</h2>${completed ? '' : `<p class="zoo-instruction">${this.ready?'Tell Tom what you see.':`Look at the ticket. Choose ${this.count===1?'one animal':this.count+' animals'}, then tap its numbered area.`}</p>${this.ready ? '' : this.mission()}`}${this.map()}${options}${this.speech()}${this.ready && !completed ? action('Next habitat','next',true):''}${completed?action('Back to activities','menu',true):''}`;
      }
      if (this.mode === 'buzz') scene = this.discovery();
      this.body.innerHTML = scene;
      const board = this.body.querySelector('.zoo-board');
      if (board) {
        board.showModal();
        this.animate(board,[{opacity:0,transform:'scale(.9)'},{opacity:1,transform:'scale(1)'}],260);
      }
      const next = this.body.querySelector('[data-action=next]');
      if (next && this.coach?.strict) next.disabled = !this.coach.stamps.has(this.index);
    }
    discovery() {
      if (this.index >= animals.length * 2) {
        return `<div class="zoo-finale">${img('01_Big_Pictures/picture-talk.webp','The five zoo habitats')}<h2>All five habitats explored!</h2>${action('Back to activities','menu',true)}</div>`;
      }
      const pluralRound = this.count > 1;
      const stops = animals.map((animal, i) => `<li data-state="${i < Math.floor(this.index/2) ? 'complete' : animal === this.item ? 'current' : 'waiting'}">${img('03_Animal_PNGs/'+animal+'.png',animal)}</li>`).join('');
      const sprites = Array.from({length:this.count}, () => img(`03_Animal_PNGs/${this.item}.png`)).join('');
      const gate = `<button type="button" class="zoo-reveal" data-action="reveal-animal" aria-label="Open the animal window"><span class="zoo-arch"></span><span class="zoo-gate-leaf"></span><span class="zoo-gate-leaf"></span><strong>Open the gate</strong></button>`;
      const buzz = pluralRound && this.revealed ? `<button class="zoo-bee" data-action="phoneme">${img('08_Pronunciation/bee.png')}Hear /z/</button>` : '';
      return `<div class="zoo-expedition"><header><h2>Zoo Trail</h2><ol class="zoo-trail" aria-label="Habitat ${Math.floor(this.index/2)+1} of five">${stops}</ol></header>
        <div class="zoo-stage${this.revealAnimal ? '' : ' zoo-closed'}"><div class="zoo-compare zoo-discovery zoo-habitat-${this.item}">${img('motion/trail-'+this.item+'.webp','','class="zoo-landscape"')}
          ${this.revealAnimal ? `<div class="zoo-animal-group" role="img" aria-label="${this.count} ${this.count===1?this.item:plural(this.item)}">${sprites}</div>` : gate}
        </div>
        <div class="zoo-turn">${this.revealAnimal ? this.speech(buzz) : `<p class="zoo-trail-prompt">Who’s behind the gate?</p>${img('motion/trail-ranger.webp','','class="zoo-ranger"')}`}
        ${this.revealed ? this.coach.panel() : ''}</div></div>
        <div class="zoo-actions">${this.index ? action('Back','prev') : ''}${this.revealed ? action(this.index===9?'Finish':pluralRound?'Next habitat':'Look again','next',true):''}</div></div>`;
    }
    async openGate(button) {
      if (button.disabled || this.revealAnimal) return;
      button.disabled = true;
      window.LearningFeedback?.play('place',button,{visualize:false});
      if (!this.motion.matches) {
        const leaves = [...button.querySelectorAll('.zoo-gate-leaf')];
        const animations = leaves.map((leaf, index) => leaf.animate([
          {transform:'rotateY(0deg)'}, {transform:`rotateY(${index ? 92 : -92}deg)`}
        ], {duration:670, easing:'cubic-bezier(.25,.7,.3,1)',fill:'forwards'}));
        animations.push(button.animate([
          {transform:'scale(1)',opacity:1},
          {transform:'scale(1.14)',opacity:1,offset:.56},
          {transform:'scale(1.85)',opacity:0}
        ],{duration:860,easing:'ease-in',fill:'forwards'}));
        await Promise.allSettled(animations.map(animation => animation.finished));
      }
      if (this.abort.signal.aborted || !button.isConnected) return;
      this.revealAnimal = true;
      this.show();
      this.root.querySelectorAll('.zoo-animal-group img').forEach((image, index) => {
        if (!this.motion.matches) image.animate([
          {opacity:0,transform:'translateY(24px) scale(.86)'},
          {opacity:1,transform:'translateY(-7px) scale(1.02)',offset:.75},
          {opacity:1,transform:'none'}
        ], {duration:430,delay:index*115,fill:'backwards',easing:'ease-out'});
      });
      if (!this.motion.matches) {
        const scene = this.body.querySelector('.zoo-discovery');
        scene.insertAdjacentHTML('beforeend',img('motion/gate-leaves.gif','','class="zoo-gate-puff"'));
        const puff = scene.querySelector('.zoo-gate-puff');
        puff.animate([{opacity:1},{opacity:1,offset:.6},{opacity:0}],{duration:540,fill:'forwards'}).finished.then(()=>puff.remove(),()=>{});
      }
      this.body.querySelector('[data-action=frame-one]')?.focus({preventScroll:true});
      if (!document.hidden) this.listen();
    }
    feedback(kind, target) {
      if (this.audio && !this.audio.paused) {
        window.LearningFeedback?.visual(kind, target, {sound:false});
      } else window.LearningFeedback?.play(kind, target);
    }
    puzzle() {
      const wrongCount = this.count === 1 ? 2 : 1;
      const other = animals[(animals.indexOf(this.item) + 1) % animals.length];
      const choices = [[this.item,this.count],[this.item,wrongCount],[other,this.count]];
      choices.push(...choices.splice(0,this.index % choices.length));
      return `<p>Which picture belongs in the story?</p><div class="zoo-options zoo-puzzle">${choices.map(([animal,count]) => `<button type="button" data-restore="${animal}" data-count="${count}">${card(animal,count)}</button>`).join('')}</div>`;
    }
    animate(target, frames, duration) {
      if (target && !this.motion.matches) target.animate(frames,{duration,easing:'cubic-bezier(.2,.65,.25,1)'});
    }
    click(button) {
      if (!button) return;
      this.status();
      const {action:act,area,quantity} = button.dataset;
      if (act === 'ticket') { this.body.querySelector('.zoo-board').showModal(); return; }
      if (act === 'start-mission') {
        button.closest('dialog').close();
        this.body.querySelector('[data-quantity]')?.focus({preventScroll:true});
        return;
      }
      if (act === 'record') { this.coach.speak(button); return; }
      if (act === 'switch-coach') {
        this.stop();
        this.coach.strict = !this.coach.strict;
        this.show();
        return;
      }
      if (act === 'compare-one' || act === 'compare-many') {
        this.play(act.slice(8)+'/'+this.item);
        return;
      }
      if (act === 'reveal-animal') { this.openGate(button); return; }
      if (act === 'missing') { this.stop(); this.missing = true; this.show(); return; }
      if (button.dataset.restore) {
        if (button.dataset.restore !== this.item || Number(button.dataset.count) !== this.count) {
          this.feedback('retry',button);
          this.status('Think about the animal and how many Tom saw.');
          return;
        }
        this.missing = false;
        this.revealed = false;
        this.show();
        this.animate(this.body.querySelector('.zoo-page'), [{opacity:.25},{opacity:1}], 260);
        this.listen();
        return;
      }
      if (act === 'menu') { LearningApp.go(menu); return; }
      if (act === 'ask') { this.listen(); return; }
      if (act === 'happy') { this.play('story/happy'); return; }
      if (act === 'phoneme') {
        this.play('phonics/z', () => {
          this.root.classList.add('zoo-buzzing');
          if (!this.motion.matches) {
            const bee = this.root.querySelector('.zoo-bee img');
            bee?.insertAdjacentHTML('afterend',img('motion/bee-flight.gif','','class="zoo-bee-motion"'));
          }
        });
        return;
      }
      if (act === 'frame-one' || act === 'frame-many') {
        if (act !== 'frame-' + numberKey(this.count)) { this.feedback('retry', button); this.status('Count again. One, or more than one?'); return; }
        this.chosenFrame = true;
        this.show();
        this.feedback('correct',this.body.querySelector('.zoo-discovery'));
        this.body.querySelector('[data-action=model]')?.focus({preventScroll:true});
        this.status('Say it first!');
        return;
      }
      if (act === 'model') {
        this.revealed = true;
        this.show();
        this.body.querySelector('[data-action=model]')?.focus({preventScroll:true});
        this.play(`${numberKey(this.count)}/${this.item}`);
        return;
      }
      if (act === 'next' || act === 'prev') {
        this.stop(); this.missing = false; this.revealAnimal = false; this.index += act === 'next' ? 1 : -1; this.revealed = false; this.chosenFrame = false; this.quantity = null; this.show();
        this.animate(this.body.querySelector('.zoo-page, .zoo-compare, .zoo-map'),[{opacity:0.35,transform:'translateX(12px)'},{opacity:1,transform:'none'}],300);
        if (this.mode === 'story') this.animate(this.body.querySelector('.zoo-page img'),[{transform:'perspective(900px) rotateY(-18deg)',opacity:.5},{transform:'none',opacity:1}],420);
        this.listen();
        return;
      }
      if (quantity) {
        this.quantity = Number(quantity);
        this.body.querySelectorAll('[data-quantity]').forEach(el => el.setAttribute('aria-pressed', el===button));
        this.status('Now tap the numbered area.');
        return;
      }
      if (!area) return;
      if (this.mode === 'picture') {
        this.selection = area; this.revealed = false; this.show();
        this.body.querySelector(`[data-area=${area}]`)?.focus({preventScroll:true});
        this.animate(this.body.querySelector('.zoo-closeup'),[{opacity:0,transform:'translateY(7px)'},{opacity:1,transform:'none'}],240);
        this.listen();
        return;
      }
      if (this.ready || !this.item) return;
      if (!this.quantity) { this.status('Choose a group of animals first.'); return; }
      if (area !== this.item) { this.feedback('retry',button); this.status('Look at the area number on the ticket.'); return; }
      if (this.quantity !== this.count) { this.feedback('retry',button); this.status('Count the animals on your ticket. Try another group.'); return; }
      const ticket = this.body.querySelector('[data-quantity][aria-pressed=true]');
      const source = ticket?.getBoundingClientRect();
      this.placed.push(this.item);
      this.show();
      const group = [...this.body.querySelectorAll('.zoo-occupants')].at(-1);
      const destination = group.getBoundingClientRect();
      if (source && !this.motion.matches) {
        const offsetX = source.left + source.width / 2 - destination.left - destination.width / 2;
        const offsetY = source.top + source.height / 2 - destination.top - destination.height / 2;
        this.animate(group, [
          {opacity:.35, transform:`translate(calc(-50% + ${offsetX}px),calc(-50% + ${offsetY}px)) scale(.48)`},
          {opacity:1, transform:'translate(-50%,-58%) scale(1.04)',offset:.85},
          {opacity:1,transform:'translate(-50%,-50%) scale(1)'}
        ], 510);
      }
      this.listen();
    }
    dispose() { this.stop(); this.coach?.dispose(); this.abort.abort(); }
  }
  function start(mode) { active?.dispose(); active = new ZooVisit(mode); }
  for (const [mode, [key,title]] of Object.entries(modes)) {
    GAME_META[key] = ['UNIT 6 · LESSON 2', title, 'Visit the zoo and tell Tom what you see.'];
    games[key] = {enter: () => start(mode)};
  }
  document.addEventListener('learning:leave-activity', () => { active?.dispose(); active = null; });
})();
