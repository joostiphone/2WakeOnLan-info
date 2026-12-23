// The devices at the top work like in the app, only faster. Nothing is sent.
const room = document.querySelector('.devices');
const lights = document.querySelectorAll('.light');
room.querySelectorAll('.device').forEach((device, index) => {
  const state = device.querySelector('.state');
  const button = device.querySelector('.power');
  button.addEventListener('click', () => {
    if (device.classList.contains('busy')) return;
    room.classList.remove('invite');
    if (device.classList.contains('awake')) {
      device.classList.remove('awake');
      lights[index].classList.remove('on');
      state.textContent = room.dataset.asleep;
      return;
    }
    const time = [4200, 2600, 3300][index];
    device.style.setProperty('--time', `${time}ms`);
    device.classList.add('busy');
    state.textContent = device.dataset.waiting;
    setTimeout(() => {
      device.classList.replace('busy', 'awake');
      lights[index].classList.add('on');
      state.textContent = room.dataset.awake;
    }, time);
  });
});
