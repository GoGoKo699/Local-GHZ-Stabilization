"""Full spin checks and an independent wall construction. Python 3.10+, NumPy, SciPy."""
from itertools import product
from functools import reduce

import numpy as np
from scipy.linalg import eigh, expm

def close(x, y, tol=2e-10):
    np.testing.assert_allclose(x, y, atol=tol, rtol=tol)

def build(n, a):
    """Tensor products in order 1 through n. Site one is the high bit."""
    ident = np.eye(2**n)
    def site(i, op):
        return reduce(np.kron, [np.eye(2**i), op, np.eye(2**(n-i-1))])
    def pair(i, op):
        return reduce(np.kron, [np.eye(2**i), op, np.eye(2**(n-i-2))])
    z = [-ident] + [site(i, np.diag([1., -1.])) for i in range(n)] + [ident]
    om = [-a] + [-1.]*(n-2) + [-a]
    h = sum(om[i]*site(i, np.array([[0.,1.],[1.,0.]])) @
            (z[i+2]-z[i])/2 for i in range(n))
    h += a*a*(ident + (z[1]-z[n])/2)
    e0, e1, e2, e3 = np.eye(4)
    q = [pair(i, np.outer(e1, e1)) for i in range(n-1)]
    h += sum(4*q[i]+2*pair(i, np.outer(e2, e2)) for i in range(n-1))
    jumps = [pair(i, 2*np.outer(e0, e1)) for i in range(n-1)]
    jumps += [pair(0, np.outer(e0, a*e0-e2)), pair(n-2, np.outer(e3, a*e3-e2))]
    return h, jumps, sum(2**(n-2-i)*q[i] for i in range(n-1))

def wall(n, a):
    b = np.eye(n, n+1) - np.eye(n, n+1, 1)
    b[0, 0], b[-1, -1] = a, -a
    return b.T @ b

def verify(n, eps):
    a = np.sqrt(2*eps/((n-1)*(1-eps)))
    h, jumps, w = build(n, a)
    hp = wall(n,a)
    path = [(2**j-1) << (n-j) for j in range(n+1)]
    sub = np.ix_(path, path)
    u = np.zeros(2**n)
    u[path] = [1.]+[a]*(n-1)+[1.]
    u /= np.linalg.norm(u)
    close(h, h.T)
    close(h[sub], hp)
    close(h @ u, 0.)
    close(2*u[0]**2, 1-eps)
    drift = 1j*(h@w-w@h)
    for l in jumps:
        close(l @ u, 0.)
        k = l.T@l
        drift += l.T@w@l - (k@w+w@k)/2
    if eigh(drift+w/2, eigvals_only=True)[-1] > 1e-9:
        raise AssertionError("cleanup inequality failed")
    # Restrict to the one-wall path only after checking full-space drift.
    spec = eigh(hp, eigvals_only=True)
    vals, vec = eigh(h)
    close(vals[1], spec[1])
    outside = np.setdiff1d(np.arange(2**n), path)
    close(h[np.ix_(outside, path)], 0.)
    for jump in jumps:
        close(jump[np.ix_(outside, path)], 0.)
        close((jump.T @ jump)[np.ix_(outside, path)], 0.)
    costs = [np.linalg.norm(l, 2)**2 for l in jumps[:-2]]
    costs[0] += np.linalg.norm(jumps[-2], 2)**2
    costs[-1] += np.linalg.norm(jumps[-1], 2)**2
    if max(costs) > 6 + 1e-12:
        raise AssertionError("per-bond strength bound exceeded")
    off = eigh(h[np.ix_(outside,outside)],eigvals_only=True)[0]
    close(off,2+spec[1]+spec[2])
    ranks = []
    for j in range(n-1):
        m = u.reshape(2**j,4,-1).transpose(1,0,2).reshape(4,-1)
        ranks.append(int(np.linalg.matrix_rank(m)))
    if ranks != [2]+[3]*(n-3)+[2]:
        raise AssertionError(ranks)
    v = vec[:,1]
    loss = sum(np.linalg.norm(l@v)**2 for l in jumps)
    close(loss, (spec[1]/a)**2*(abs(v[0])**2+abs(v[-1])**2))
    print(f"n={n} epsilon={eps:.10g} a={a:.10g} gap={spec[1]:.14g} "
          f"width={vals[-1]:.12g} off-path={off:.14g} ranks={ranks} loss={loss:.14g}")
    if n!=6 or abs(a-.2)>1e-10:
        return
    # Build the path superoperator by acting on matrix units, independently of
    # the Kronecker vectorization in certify_path.py.
    def action(x):
        f = -1j*(hp@x-x@hp)
        for l in jumps:
            r = l[sub]
            f += r@x@r.T-(r.T@r@x+x@r.T@r)/2
        return f.ravel()
    d = n+1
    gen = np.stack([action(row.reshape(d,d)) for row in np.eye(d*d)],axis=1)
    eig = np.linalg.eigvals(gen)
    lgap = -np.sort(eig.real)[-2]
    init = np.outer(v[path],v[path])
    end = (expm(gen/spec[1])@init.ravel()).reshape(d,d)
    trace_distance = np.abs(eigh(end-np.outer(u[path],u[path]),eigvals_only=True)).sum()/2
    rate = action(init).reshape(d,d)
    close(lgap,.001790701766693)
    close(trace_distance,.872716,1e-6)
    close(loss,.004156373549354)
    close(-np.trace(init@rate).real,loss*(1-abs(v[path[0]])**2))
    close((u[path]@rate@u[path]).real,loss/(2+(n-1)*a*a))
    print(f"  Liouvillian gap={lgap:.14g}, D(1/Delta)={trace_distance:.14g}, "
          f"initial population loss={-np.trace(init@rate).real:.14g}, "
          f"target gain={(u[path]@rate@u[path]).real:.14g}")

def larger():
    print("At epsilon=1/11, path-only loss/gap")
    for n in (6,12,24,48,96,192):
        a = np.sqrt(.2/(n-1))
        vals, vec = eigh(wall(n,a))
        r = (a*vec[0,1]-vec[1,1])**2+(a*vec[-1,1]-vec[-2,1])**2
        print(n, f"{r/vals[1]:.10g}")

if __name__ == "__main__":
    for size, error in product((4,6,8), (1/8,1/11,.0001)):
        verify(size,error)
    larger()
