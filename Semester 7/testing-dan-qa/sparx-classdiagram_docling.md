Products Pricing Support

Resources Tutorials UML 2 Tutorial Resources UML Tutorial Solutions Community Download Now

Class Diagram Login

## UML 2 Tutorial - Class Diagram

## Class Diagrams

The class diagram shows the building blocks of any object-orientated system. Class diagrams depict a static view of the model, or part of the model, describing what attributes and behavior it has rather than detailing the methods for achieving operations. Class diagrams are most useful in illustrating relationships between classes and interfaces. Generalizations, aggregations, and associations are all valuable in reflecting inheritance, composition or usage, and connections respectively.

The diagram below illustrates aggregation relationships between classes. The lighter aggregation indicates that the class "Account" uses AddressBook, but does not necessarily contain an instance of it. The strong, composite agaa   o cos  o  o d ce so    cge classes, for example Contact and ContactGroup values will be contained in AddressBook.

![Image](sparx-classdiagram_docling_artifacts/image_000000_7ea10d7f98aeca0d2e45f8946a71e7dfca0db23975d5be13ef60675381545d83.png)

Search...

X

## Class Notation

Cla          s s      sthe operations and attributes. Compartments are used to divide the class name, attributes and operations.

l   s  s  ts cs c   cos s  c ils the attributes, with the "center" attribute showing initial values. The final compartment shows the operations setWidth, setLength and setPosition and their parameters. The notation that precedes the attribute, or operation name, indicates the visibility of the element: if the + symbol is used, the attribute, or operation, has a public level of visibility; if a - symbol is used, the attribute, or operation, is private. In addition the # symbol allows an operation, or attribute, to be defined as protected, while the ~ symbol indicates package visibility.

![Image](sparx-classdiagram_docling_artifacts/image_000001_deb059960fc6fdf2a7de6c10a13b9c48585644e246626af99268db89432fa482.png)

## Interfaces

An interface is a specification of behavior that implementers agree to meet; it is a contract. By realizing an interface, classes are guaranteed to support a required behavior, which allows the system to treat non-related elements in the same way – that is, through the common interface.

![Image](sparx-classdiagram_docling_artifacts/image_000002_bb042207f7a8c3c24694437ff4c91a1482861469151a218903df76ded07b44a4.png)

Interfaces may be drawn in a similar style to a class, with operations specified, as shown below. They may also be drawn as a circle with no explicit operations detailed. When drawn as a circle, realization links to the circle form of notation are drawn without target arrows.

![Image](sparx-classdiagram_docling_artifacts/image_000003_b0964d2a96443f5cb4f24f640c9ba9495b4226a1a3315155830c69135c157a54.png)

## Tables

Although not a part of the base UML, a table is an example of what can be done with stereotypes. It is drawn with a small table icon in the upper right corner. Table attributes are stereotyped «column». Most tables will have a primary key, being one or more fields that form a unique combination used to access the table, plus a primary key ospe   n          s d «d s   ld th«h»              d     kk.

![Image](sparx-classdiagram_docling_artifacts/image_000004_5a86ffbe8dbb51dda1d9778866dde81cf3bf736762424bdbde78f0a6fae3f797.png)

## Associations

An association implies two model elements have a relationship - usually implemented as an instance variable in one class. This connector may include named roles at each end, cardinality, direction and constraints. Association is the general relationship type between elements. For more than two elements, a diamond representation toolbox element can be used as well. When code is generated for class diagrams, named association ends become n e e  e  ee      e      she "Player"class.

![Image](sparx-classdiagram_docling_artifacts/image_000005_063214da390beceb320bb6f86a6ff07d411a146a2c8c34fc0cfbffc67cc3f223.png)

## Generalizations

A generalization is used to indicate inheritance. Drawn from the specific classifier to a general classifier, the generalize implication is that the source inherits the target's characteristics. The following diagram shows a parent class generalizing a child class. Implicitly, an instantiated object of the Circle class will have attributes x\_position, The following diagram shows an equivalent view of the same information.

![Image](sparx-classdiagram_docling_artifacts/image_000006_a510c6c836693bd09ee7c222b8cab3025778d000042f1f829391ddafd1685e6f.png)

![Image](sparx-classdiagram_docling_artifacts/image_000007_5da3279103233f44387828ee229416bde13947c6157c326953731427d355664c.png)

## Aggregations

Aggregations are used to depict elements which are made up of smaller components. Aggregation relationships are shown by a white diamond-shaped arrowhead pointing towards the target or parent class.

A stronger form of aggregation - a composite aggregation - is shown by a black diamond-shaped arrowhead and is us   i            i    o ite aggregation is deleted, usually all of its parts are deleted with it; however a part can be individually removed from a composition without having to delete the entire composition. Compositions are transitive, asymmetric relationships and can be recursive.

The following diagram illustrates the difference between weak and strong aggregations. An address book is made up of a multiplicity of contacts and contact groups. A contact group is a virtual grouping of contacts; a contact may Gos s o s   o  o      o    s  i be deleted too; if you delete a contact group, no contacts will be deleted.

![Image](sparx-classdiagram_docling_artifacts/image_000008_93d98811d05443f8521c040e6c9dd0e0ef091e95d2a86e48ee239d0f0eeb7658.png)

association link between the two classes: the role the employee takes up on the project is a complex entity in its own right and contains detail that does not belong in the employee or project class. For example, an employee may be working on several projects at the same time and have different job titles and security levels on each.

![Image](sparx-classdiagram_docling_artifacts/image_000009_bb89118b7e1a6e6f560a7f6e34ec56c98aa2a960c80be8e1a357958013d7b03c.png)

## Dependencies

A dependency is used to model a wide range of dependent relationships between model elements. It would normally be used early in the design process where it is known that there is some kind of link between two elements, but it is too early to know exactly what the relationship is. Later in the design process, dependencies will be te   (s e «» «t» «e»  e  s th more specific type of connector.

## Traces

The trace relationship is a specialization of a dependency, linking model elements or sets of elements that represent the same idea across models. Traces are often used to track requirements and model changes. As changes can occur in both directions, the order of this dependency is usually ignored. The relationship's properties can specify the trace mapping, but the trace is usually bi-directional, informal and rarely computable.

## Realizations

The source object implements or realizes the destination. Realizations are used to express traceability and cos s s s e s s s  s s  s s   - s s s si turn realized by some classes, which in turn are realized by a component, etc. Mapping requirements, classes, etc. across the design of your system, up through the levels of modeling abstraction, ensures the big picture of your system remembers and reflects all the little pictures and details that constrain and define it. A realization is shown as a dashed line with a solid arrowhead.

![Image](sparx-classdiagram_docling_artifacts/image_000010_86f4361eeb3881f55eb1182774f0f3ce48577257e3c437b69811b178ab68f9df.png)

## Nestings

A nesting is connector that shows the source element is nested within the target element. The following diagram shows the definition of an inner class, although in EA it is more usual to show them by their position in the project view hierarchy.

![Image](sparx-classdiagram_docling_artifacts/image_000011_a7f5575da65943add18fde9d03156335a8ec16db487e469e1ff81e5bfb53af68.png)

## Create your own Class Diagram!

![Image](sparx-classdiagram_docling_artifacts/image_000012_9b642078c58af6e10c4b7061cbbf00eef96e16e0ea346edd1e560c77713d1523.png)

Download your free Enterprise Architect trial

No registration required.

## stay in touch

UML at a Glance UML Tools PHP UML Modeling Business Process Modeling Model Driven Architecture RequirementsManagement Software Development Solutions Corporate Government Small/Medium Enterprise IT Professionals Trainers Academic

## Products

Enterprise Architect Pro Cloud Server Prolaborate

© 2000 - 2026 Sparx Systems Pty Ltd. All rights Reserved. Legal Privacy About us Resources UML 2.0 Tutorial Corporate Resources Developer Resources Media Resources

## Support

## Global Partners

Online Manual User Forum Report a Bug Feature Request Compare Editions System Requirements Trainers

Resellers

Sister Companies

Technical Pa

Standards C

Book a Demo