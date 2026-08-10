import numpy as np
def avoided_crossing():
 R=.23;a=.05;c=.01;H=np.array([[a*R,c],[c,-a*R]]);exact=np.array([-np.sqrt((a*R)**2+c*c),np.sqrt((a*R)**2+c*c)]);return {'name':'avoided_crossing','max_abs_error':float(np.max(np.abs(np.linalg.eigvalsh(H)-exact))),'pass':bool(np.allclose(np.linalg.eigvalsh(H),exact,atol=1e-12))}
def unitary_similarity():
 rng=np.random.default_rng(1);A=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));H=(A+A.conj().T)/2;Q,_=np.linalg.qr(rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)));Hp=Q.conj().T@H@Q;err=float(np.max(np.abs(np.linalg.eigvalsh(H)-np.linalg.eigvalsh(Hp))));return {'name':'unitary_similarity','max_abs_error':err,'pass':err<1e-12}
def pauli_roundtrip():
 I=np.eye(2);X=np.array([[0,1],[1,0]]);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1,-1]);H=np.array([[.2,.03-.04j],[.03+.04j,-.1]]);ops=[I,X,Y,Z];c=[np.trace(P@H)/2 for P in ops];Hr=sum(ci*P for ci,P in zip(c,ops));err=float(np.linalg.norm(H-Hr));return {'name':'pauli_roundtrip','error':err,'pass':err<1e-12}
TASKS=[avoided_crossing,unitary_similarity,pauli_roundtrip]
