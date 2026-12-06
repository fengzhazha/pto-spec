import React from 'react';
import type {PtoSystemRegister} from '@site/src/types/pto';
import styles from './PtoWorkbench.module.css';

export default function SystemRegisterIndex({registers, sourceUrl, chinese}: {
  registers: PtoSystemRegister[];
  sourceUrl: string;
  chinese: boolean;
}): React.JSX.Element {
  return (
    <section className={styles.section} aria-labelledby="system-register-index">
      <h2 id="system-register-index">{chinese ? '系统寄存器索引' : 'System register index'}</h2>
      <p><a href={sourceUrl}>{chinese ? '系统寄存器的 ASL 来源' : 'System register ASL source'} ↗</a></p>
      <table>
        <thead>
          <tr>
            <th scope="col">{chinese ? '寄存器' : 'Register'}</th>
            <th scope="col">{chinese ? '地址或低位索引' : 'Address or low index'}</th>
            <th scope="col">{chinese ? '范围' : 'Scope'}</th>
            <th scope="col">{chinese ? '访问类型' : 'Access'}</th>
          </tr>
        </thead>
        <tbody>
          {registers.map((register) => (
            <tr key={register.name} id={`register-${register.name}`}>
              <th scope="row"><code>{register.name}</code></th>
              <td><code>{register.scope === 'base' ? register.address : register.low_index}</code></td>
              <td>{register.scope === 'base' ? (chinese ? '基础' : 'Base') :
                register.fixed_context === undefined ? (chinese ? '上下文寄存器族' : 'Context family') :
                  `ACR${register.fixed_context}`}</td>
              <td><code>{register.access}</code></td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}
